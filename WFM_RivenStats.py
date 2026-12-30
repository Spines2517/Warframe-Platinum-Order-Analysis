"""紫卡詞條占比：每週一輪，數每把武器目前全部的紫卡掛單上，各種詞條出現幾次 (不分價格；只存統計，不存賣家、價格與單張掛單)。
用法 (在 repo 根目錄): python WFM_RivenStats.py [最多跑幾分鐘]
                        python WFM_RivenStats.py check     # 第三晚跑完還有缺就以錯誤結束，觸發通知
結束代碼 0 = 這一輪已全部完成；3 = 時間到，還有武器沒抓 (下次接著抓)；1 = 出錯
輸出 data/riven/stats.json  {武器 slug: {t 抓取時間 UTC, n 掛單數, pos/neg {詞條: 張數}, bad 有問題時的說明}}、attrs.json 詞條的官方名稱

避免漏資料的做法：
- 每輪從台灣週六 03:00 起算，只抓「這一輪還沒抓好」的武器。哪天沒跑、跑到一半中斷，隔天會自動從剩下的接著抓。
- 市場網站一次最多給 100 筆，所以由低到高、由高到低各查一次，確定中間沒有缺口才算抓齊；有缺口就依極性、洗過沒、段位、洗卡次數切細再查。
- 查詢失敗、沒抓齊、或掛單數比上次突然少一半以上：保留上次的數字、標上 bad，隔天重抓；連續兩次都一樣少才當成是真的。
"""
import collections, datetime as dt, sys, time
from WFM_Rivens import API, Blocked, get, load, store

INTERVAL = 4.0      # 掛單查詢官方說明約每分鐘 10～20 次 → 每 4 秒一次
CAP = 100           # 一次查詢最多回傳幾筆
UTC = dt.timezone.utc


def round_start(now):
    """這一輪的起點：最近一個台灣週六 03:00 (= UTC 週五 19:00)"""
    d = now.replace(hour=19, minute=0, second=0, microsecond=0) - dt.timedelta(days=(now.weekday() - 4) % 7)
    return d if d <= now else d - dt.timedelta(days=7)


def price(a): return a.get("buyout_price") or a.get("starting_price") or 0


def search(weapon, sort, **q):
    r = get(f"{API}/v1/auctions/search?type=riven&weapon_url_name={weapon}&sort_by={sort}" + "".join(f"&{k}={v}" for k, v in q.items()), INTERVAL)
    if r is None: raise ValueError("查詢被拒絕")
    return r.json()["payload"]["auctions"]


def crawl(weapon):
    """回傳 (全部掛單 {id: 掛單}, 有沒有抓齊)"""
    seen, full = {}, [True]

    def go(pol, lo, hi, m0, m1):
        q = {}
        if pol: q["polarity"] = pol
        if (lo, hi) != (0, 9999): q.update(re_rolls_min=lo, re_rolls_max=hi)
        if (m0, m1) != (8, 16): q.update(mastery_rank_min=m0, mastery_rank_max=m1)
        a = search(weapon, "price_asc", **q); seen.update((x["id"], x) for x in a)
        if len(a) < CAP: return
        b = search(weapon, "price_desc", **q); seen.update((x["id"], x) for x in b)
        overlap = {x["id"] for x in a} & {x["id"] for x in b}
        if overlap and price(a[-1]) > price(b[-1]): return      # 兩邊的價格範圍交錯，中間沒有缺口；價格剛好相同時可能漏，要再切
        if not pol:
            for p in ("madurai", "vazarin", "naramon"): go(p, lo, hi, m0, m1)
        elif lo == 0 and hi: go(pol, 0, 0, m0, m1); go(pol, 1, hi, m0, m1)
        elif m0 < m1: m = (m0 + m1) // 2; go(pol, lo, hi, m0, m); go(pol, lo, hi, m + 1, m1)
        elif lo < hi: r = lo + min((hi - lo) // 2, max(lo, 5)); go(pol, lo, r, m0, m1); go(pol, r + 1, hi, m0, m1)
        elif not overlap: full[0] = False
    go(None, 0, 9999, 8, 16)
    return seen, full[0]


def merge(old, got, full, now):
    """新結果可信就採用；可疑就保留舊的並標上 bad"""
    n = len(got)
    if old and old["n"] >= 20 and n < old["n"] / 2 and not ("low" in old and abs(n - old["low"]) <= max(old["low"] / 2, 3)):
        return {**old, "bad": f"掛單數從 {old['n']} 掉到 {n}，隔天再確認", "low": n}
    if not full and old and not old.get("bad", "").startswith("沒抓齊"): return {**old, "bad": f"沒抓齊 ({n} 張)"}
    pos, neg = collections.Counter(), collections.Counter()
    for a in got.values():
        for x in a["item"].get("attributes") or []: (pos if x["positive"] else neg)[x["url_name"]] += 1
    out = {"t": now.strftime("%Y-%m-%d %H:%M"), "n": n, "pos": dict(pos.most_common()), "neg": dict(neg.most_common())}
    return out if full else {**out, "bad": f"沒抓齊 ({n} 張)"}


def update_attrs():
    got = {}
    for i, lang in enumerate(("zh-hant", "zh-hans")):
        for x in get(f"{API}/v2/riven/attributes", Language=lang).json()["data"]:
            en = x["i18n"]["en"]["name"]
            got.setdefault(x["slug"], [en, en, en])[i] = (x["i18n"].get(lang) or {}).get("name") or en
    if got: store("attrs.json", got)


def missing(names, old, start):
    return [s for s in names if s not in old or old[s]["t"] < start or old[s].get("bad")]


def check():
    """週六、週日兩晚應該抓完，週一凌晨是補抓；補完還有缺才通知，而且一輪只通知一次"""
    now = dt.datetime.now(UTC); start = round_start(now); names = load("names.json", {}); old = load("stats.json", {})
    rest = missing(names, old, start.strftime("%Y-%m-%d %H:%M"))
    print(f"這一輪還缺 {len(rest)} / {len(names)} 把：" + "、".join(f"{s} ({old.get(s, {}).get('bad') or '還沒抓到'})" for s in rest[:20]))
    return 1 if rest and (now - start).days == 2 else 0


def main():
    end = time.time() + float(sys.argv[1] if len(sys.argv) > 1 else 300) * 60
    names, weekly = load("names.json", {}), load("weekly.json", {})
    if not names: sys.exit("沒有 data/riven/names.json，請先執行 WFM_Rivens.py")
    pop = {k: v[2] for k, v in weekly[max(weekly)].items()} if weekly else {}
    old = {k: v for k, v in load("stats.json", {}).items() if k in names}
    now = dt.datetime.now(UTC); start = round_start(now).strftime("%Y-%m-%d %H:%M"); today = now.strftime("%Y-%m-%d %H:%M")
    todo = missing(names, old, start)
    tried = lambda s: old.get(s, {}).get("try", "")          # 今天試過還是有問題的，同一晚不再重試，免得卡在同幾把
    todo = [s for s in todo if tried(s)[:10] != today[:10] or not old[s].get("bad")]
    todo.sort(key=lambda s: (old.get(s, {}).get("t", ""), -pop.get(names[s][2].lower(), 0)))
    print(f"這一輪從 {start} UTC 起算，剩 {len(todo)} / {len(names)} 把", flush=True)
    if not todo: return 0
    update_attrs()
    fails = 0; done = 0
    for s in todo:
        if time.time() > end: break
        t = time.time()
        try:
            got, full = crawl(s); fails = 0
            old[s] = merge(old.get(s), got, full, dt.datetime.now(UTC))
        except (Blocked, ValueError, KeyError) as e:
            fails += 1; msg = f"查詢失敗：{type(e).__name__}"
            old[s] = {**old.get(s, {"t": "", "n": 0, "pos": {}, "neg": {}}), "bad": msg}
            print("⚠️", s, msg, e, flush=True)
        if old[s].get("bad"): old[s]["try"] = today
        else: done += 1
        store("stats.json", old)
        print(f"{s} {old[s]['n']} 張 {time.time() - t:.0f}s {old[s].get('bad', '')}", flush=True)
        if fails >= 5: print("::error::連續 5 把查詢失敗，先停，下次接著抓"); return 1
    else: return 0
    return 3


if __name__ == "__main__":
    sys.exit(check() if sys.argv[1:] == ["check"] else main())
