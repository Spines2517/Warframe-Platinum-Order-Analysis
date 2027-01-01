"""紫卡資料：DE 官方每週公布的成交統計 (每週一台灣 08:00 更新，內容是前一週的成交)。不抓市場網站的掛單。
用法 (在 repo 根目錄): python WFM_Rivens.py     # 幾秒；每輪建站前執行
輸出 (data/riven/)：
  names.json     武器的官方名稱 {slug: [繁, 簡, 英]}
  types.json     武器的紫卡類型 {slug: [官方成交檔的類型, 市場的 group, 市場的 rivenType]}，沒有就是空字串
  veiled.json    {週: {未開紫卡的類型: [成交中位數, 熱門度]}}
  weekly.json    {週: {武器英文名(小寫): [未洗中位數, 已洗中位數, 熱門度]}}
"""
import datetime as dt, json, os, re, time
import requests

API = "https://api.warframe.market"
DE = "https://www-static.warframe.com/repos/weeklyRivensPC.json"
ARCHIVE = "https://warframe-weekly-rivens-archive.pages.dev/PC/{}_weeklyRivensPC.json"   # 社群保存的歷史檔 (MIT)，只用來補缺的週
OUT = os.environ.get("RIVEN_DIR", "data/riven")
FIRST_WEEK = "2025_W41"      # 社群歷史檔從這一週起每週都有
KEEP_WEEKS = 157             # 最多留三年
HEADERS = {"User-Agent": "WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)",
           "Accept": "application/json", "Platform": "pc", "Crossplay": "true"}
session = requests.Session(); session.headers.update(HEADERS)
_last = 0.0
_detype = {}                 # {武器英文名(小寫): 官方成交檔寫的紫卡類型}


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
    out, veil = {}, {}
    for d in rows:
        if not d["compatibility"]:                   # 未揭開的紫卡
            veil[(d.get("itemType") or "").replace(" Riven Mod", "").strip().lower()] = [d["median"], d["pop"]]
            continue
        if d.get("itemType"): _detype[d["compatibility"].lower()] = d["itemType"].replace(" Riven Mod", "").strip().lower()
        w = out.setdefault(d["compatibility"].lower(), [None, None, 0])
        w[1 if d["rerolled"] else 0] = d["median"]
        w[2] += d["pop"]
    return out, veil


def update_weekly():
    weekly, veiled = load("weekly.json", {}), load("veiled.json", {})
    today = dt.datetime.now(dt.timezone.utc).date()
    wk = lambda d: "{}_W{:02d}".format(*d.isocalendar()[:2])
    this = wk(today)
    d = today - dt.timedelta(weeks=KEEP_WEEKS)
    while wk(d) < this:                              # 補缺的週
        k = wk(d); d += dt.timedelta(weeks=1)
        if k >= FIRST_WEEK and (k not in weekly or k not in veiled):
            try: r = get(ARCHIVE.format(k)); got, veil = parse_de(r.content.decode("utf-8-sig")) if r else (None, None)
            except (Blocked, ValueError): got = None
            if got: weekly.setdefault(k, got); veiled[k] = veil; print("補上", k, len(got), flush=True)
    r = get(DE)
    now, veil = parse_de(r.content.decode("utf-8-sig"))
    if len(now) < 100: raise ValueError(f"官方成交資料只有 {len(now)} 把武器，格式可能改了")
    prev = [k for k in sorted(weekly) if k < this]
    if not prev or weekly[prev[-1]] != now: weekly[this], veiled[this] = now, veil     # 官方還沒換週時內容和上週相同，不重複記
    for k in sorted(weekly)[:-KEEP_WEEKS]: del weekly[k]
    store("weekly.json", weekly); store("veiled.json", {k: v for k, v in veiled.items() if k in weekly})
    print("每週成交：", len(weekly), "週，最新", max(weekly), flush=True)
    return weekly


def update_names():
    got, types = {}, {}
    for i, lang in enumerate(("zh-hant", "zh-hans")):
        for x in get(f"{API}/v2/riven/weapons", Language=lang).json()["data"]:
            en = x["i18n"]["en"]["name"]
            got.setdefault(x["slug"], [en, en, en])[i] = (x["i18n"].get(lang) or {}).get("name") or en
            types[x["slug"]] = [_detype.get(en.lower(), ""), x.get("group") or "", x.get("rivenType") or ""]
    if got: store("names.json", got)
    if types: store("types.json", types)


def main():
    os.makedirs(OUT, exist_ok=True)
    update_weekly()
    update_names()


if __name__ == "__main__":
    main()
