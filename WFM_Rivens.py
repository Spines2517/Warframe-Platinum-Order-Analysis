"""紫卡資料：官方每週成交統計 + 市場網站的紫卡掛單 (只存統計結果，不存賣家與單張掛單)。
用法 (在 repo 根目錄): python WFM_Rivens.py [最多跑幾分鐘]     # 需要能連 api.warframe.market
                        python WFM_Rivens.py weekly             # 只更新官方每週成交 (幾秒)，每輪建站前執行
輸出 (data/riven/)：
  names.json     武器與詞條的官方名稱 {weapons|attrs: {slug: [繁, 簡, 英]}}
  weekly.json    {週: {武器英文名(小寫): [未洗中位數, 已洗中位數, 熱門度]}}
  run.json       最近一次抓掛單的開始與結束時間 (UTC+8)
  listings.json  {武器 slug: 掛單數、最低的幾個賣價、正面／負面詞條各有幾張}
掛單查詢一次最多給 100 筆，所以條件要切細再合併，全部武器一輪抓不完：每次先抓最久沒更新的，時間到就存檔，下一次接著抓。
"""
import collections, datetime as dt, json, os, re, sys, time
import requests

API = "https://api.warframe.market"
DE = "https://www-static.warframe.com/repos/weeklyRivensPC.json"
ARCHIVE = "https://warframe-weekly-rivens-archive.pages.dev/PC/{}_weeklyRivensPC.json"   # 社群保存的歷史檔 (MIT)，只用來補缺的週
OUT = os.environ.get("RIVEN_DIR", "data/riven")
FIRST_WEEK = "2025_W41"      # 社群歷史檔最早的一週
KEEP_WEEKS = 157             # 最多留三年
INTERVAL = 4.0               # 掛單查詢官方說明約每分鐘 10～20 次 → 每 4 秒一次
CAP = 100                    # 一次查詢最多回傳幾筆
MAX_AGE, MAX_PRICE = 90, 2000   # 掛超過 90 天、開價超過 2000 白金的不算認真賣 (只影響最低價，詞條占比照算)
KEEP_LOW = 15                # 每把武器各留幾個最低賣價 (網站建置時再排除 1 白金之類的佔位價)
HEADERS = {"User-Agent": "WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)",
           "Accept": "application/json", "Platform": "pc", "Crossplay": "true"}
session = requests.Session(); session.headers.update(HEADERS)
_last = 0.0


class Blocked(Exception):
    pass


def get(url, interval=0.5, **headers):
    """成功回傳 Response；404 回傳 None；一直失敗就丟出 Blocked。"""
    global _last
    for i in range(4):
        time.sleep(max(0, interval - (time.time() - _last)))
        _last = time.time()
        try:
            r = session.get(url, timeout=40, headers=headers)
        except requests.RequestException as e:
            print(f"[請求例外] {url} {e}", flush=True); time.sleep(10 * 2 ** i); continue
        if r.status_code == 200: return r
        if r.status_code == 404: return None
        print(f"[{r.status_code}] {url} {r.text[:120]!r}", flush=True)
        if r.status_code == 400: return None
        time.sleep(15 * 2 ** i)
    raise Blocked(url)


def load(name, default):
    p = os.path.join(OUT, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def store(name, obj):
    """一個鍵一行，git 看得出改了哪些"""
    p = os.path.join(OUT, name)
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        f.write("{\n" + ",\n".join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(obj[k], ensure_ascii=False, separators=(",", ":")) for k in sorted(obj)) + "\n}\n")
    os.replace(p + ".tmp", p)


# ---------- 官方每週成交 ----------
def parse_de(text):
    """官方檔案不是標準 JSON (鍵沒有引號、字串用單引號)"""
    try: rows = json.loads(text)
    except ValueError: rows = json.loads(re.sub(r"(\n\s*)(\w+):", r'\1"\2":', text).replace("'", '"'))
    out = {}
    for d in rows:
        if not d["compatibility"]: continue          # 未揭開的紫卡
        w = out.setdefault(d["compatibility"].lower(), [None, None, 0])
        w[1 if d["rerolled"] else 0] = d["median"]
        w[2] += d["pop"]
    return out


def update_weekly():
    weekly = load("weekly.json", {})
    today = dt.datetime.now(dt.timezone.utc).date()
    wk = lambda d: "{}_W{:02d}".format(*d.isocalendar()[:2])
    this = wk(today)
    d = today - dt.timedelta(weeks=KEEP_WEEKS)
    while wk(d) < this:                              # 補缺的週
        k = wk(d); d += dt.timedelta(weeks=1)
        if k >= FIRST_WEEK and k not in weekly:
            try: r = get(ARCHIVE.format(k)); got = parse_de(r.content.decode("utf-8-sig")) if r else None
            except (Blocked, ValueError): got = None
            if got: weekly[k] = got; print("補上", k, len(got), flush=True)
    r = get(DE)
    now = parse_de(r.content.decode("utf-8-sig"))
    if len(now) < 100: raise ValueError(f"官方成交資料只有 {len(now)} 把武器，格式可能改了")
    prev = [k for k in sorted(weekly) if k < this]
    if not prev or weekly[prev[-1]] != now: weekly[this] = now     # 官方還沒換週時內容和上週相同，不重複記
    for k in sorted(weekly)[:-KEEP_WEEKS]: del weekly[k]
    store("weekly.json", weekly)
    print("每週成交：", len(weekly), "週，最新", max(weekly), flush=True)
    return weekly


def update_names():
    names = load("names.json", {"weapons": {}, "attrs": {}})
    for key, path in (("weapons", "weapons"), ("attrs", "attributes")):
        got = {}
        for i, lang in enumerate(("zh-hant", "zh-hans")):
            for x in get(f"{API}/v2/riven/{path}", Language=lang).json()["data"]:
                en = x["i18n"]["en"]["name"]
                got.setdefault(x["slug"], [en, en, en])[i] = (x["i18n"].get(lang) or {}).get("name") or en
        if got: names[key] = got
    store("names.json", names)
    return names


# ---------- 掛單 ----------
def search(weapon, sort, **q):
    u = f"{API}/v1/auctions/search?type=riven&weapon_url_name={weapon}&sort_by={sort}" + "".join(f"&{k}={v}" for k, v in q.items())
    r = get(u, INTERVAL)
    return {a["id"]: a for a in r.json()["payload"]["auctions"]} if r else {}


def crawl(weapon, deadline):
    """回傳 (全部掛單, 有沒有抓齊)。由低到高、由高到低各查一次；兩邊沒有重疊就代表中間有缺，再切細。"""
    seen, full = {}, [True]

    def go(pol, lo, hi, m0, m1):
        q = {}
        if pol: q["polarity"] = pol
        if (lo, hi) != (0, 9999): q.update(re_rolls_min=lo, re_rolls_max=hi)
        if (m0, m1) != (8, 16): q.update(mastery_rank_min=m0, mastery_rank_max=m1)
        a = search(weapon, "price_asc", **q); seen.update(a)
        if len(a) < CAP: return
        b = search(weapon, "price_desc", **q); seen.update(b)
        if a.keys() & b.keys(): return
        if time.time() > deadline: full[0] = False; return
        if not pol:
            for p in ("madurai", "vazarin", "naramon"): go(p, lo, hi, m0, m1)
        elif lo == 0 and hi: go(pol, 0, 0, m0, m1); go(pol, 1, hi, m0, m1)
        elif m0 < m1: m = (m0 + m1) // 2; go(pol, lo, hi, m0, m); go(pol, lo, hi, m + 1, m1)
        elif lo < hi: r = lo + min((hi - lo) // 2, max(lo, 5)); go(pol, lo, r, m0, m1); go(pol, r + 1, hi, m0, m1)
        else: full[0] = False
    go(None, 0, 9999, 8, 16)
    return seen, full[0]


def summarize(auctions, full, now):
    pos, neg, low = collections.Counter(), collections.Counter(), ([], [])
    for a in auctions.values():
        for x in a["item"].get("attributes") or []: (pos if x["positive"] else neg)[x["url_name"]] += 1
        p = a.get("buyout_price")
        if p and p <= MAX_PRICE and (now - dt.datetime.fromisoformat(a["created"])).days <= MAX_AGE:
            low[1 if (a["item"].get("re_rolls") or 0) > 0 else 0].append(p)
    return {"t": now.strftime("%Y-%m-%d"), "n": len(auctions), "full": full, "low": [sorted(x)[:KEEP_LOW] for x in low],
            "cred": [len(x) for x in low], "pos": dict(pos.most_common()), "neg": dict(neg.most_common())}


def main():
    if sys.argv[1:] == ["weekly"]:
        os.makedirs(OUT, exist_ok=True); update_weekly(); return
    minutes = float(sys.argv[1]) if len(sys.argv) > 1 else 300
    now8 = lambda: dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S")
    start = now8(); t0 = time.time(); end = t0 + minutes * 60
    os.makedirs(OUT, exist_ok=True)
    weekly = update_weekly(); names = update_names()
    listings = {k: v for k, v in load("listings.json", {}).items() if k in names["weapons"]}
    pop = {k: v[2] for k, v in weekly[max(weekly)].items()}
    # 最久沒更新的先抓；同一天的 (含從沒抓過的) 依熱門度
    order = sorted(names["weapons"], key=lambda s: (listings.get(s, {}).get("t", ""), -pop.get(names["weapons"][s][2].lower(), 0)))
    done = 0
    try:
        for s in order:
            if time.time() > end: break
            got, full = crawl(s, end + 600)
            listings[s] = summarize(got, full, dt.datetime.now(dt.timezone.utc)); done += 1
            if done % 10 == 0: store("listings.json", listings); print(f"{done} 把，{time.time() - t0:.0f}s，{s} {len(got)} 張", flush=True)
    except Blocked as e:
        print(f"::warning::紫卡掛單查詢一直失敗，先存目前抓到的 {done} 把：{e}", flush=True)
    store("listings.json", listings)
    if done: store("run.json", {"start": start, "end": now8(), "weapons": done})
    print(f"完成 {done} / {len(order)} 把，已有資料 {len(listings)} 把，{time.time() - t0:.0f}s", flush=True)
    if not done: sys.exit(1)


if __name__ == "__main__":
    main()
