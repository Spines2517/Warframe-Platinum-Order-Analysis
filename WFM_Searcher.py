import csv
import datetime
import gzip
import json
import os
import sys
import time

import requests
# gspread / google-auth 只有在要寫 Google 試算表時才載入 (見 write_sheets)，沒有 GOOGLE_CREDENTIALS 也能只存快照

# ===================== 設定 =====================
API_BASE = "https://api.warframe.market/v2"
HEADERS = {
    "User-Agent": "WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)",
    "Accept": "application/json",
    "Language": "zh-hant",
    "Platform": "pc",
    "Crossplay": "true",     # 連同其他平台可跨平台交易的掛單 (2026-12-30 起；之前的快照只有 PC)
}
MIN_INTERVAL = 0.35          # 每次請求最小間隔（秒），約 3 req/s 以下
RETRIES = 3                  # 單一請求最多嘗試次數
BACKOFF_BASE = 5             # 失敗後等待 5、10、20 秒
CATALOG = os.environ.get("CATALOG", "data/items.json")            # 官方商品資料 (每輪更新，有變動才會改到檔案)
CHANGES = os.environ.get("CHANGES", "data/item_changes.csv")      # 商品清單的變動紀錄 (只增不減)
SNAPSHOT_DIR = os.environ.get("SNAPSHOT_DIR", "data/snapshots")   # 每次執行存一份原始快照
MAX_CONSECUTIVE_FAILS = 8    # 連續失敗幾個物品就判定被擋，直接中止
MIN_SUCCESS_RATIO = 0.8      # 成功抓到的物品比例低於此值，就不寫入任何資料
# =================================================

session = requests.Session()
session.headers.update(HEADERS)
_last_request = 0.0


def get_json(url):
    """帶節流、重試與退避的 GET。成功回傳 dict，失敗回傳 None。"""
    global _last_request
    for attempt in range(RETRIES):
        wait = MIN_INTERVAL - (time.time() - _last_request)
        if wait > 0:
            time.sleep(wait)
        _last_request = time.time()

        try:
            resp = session.get(url, timeout=30)
        except requests.RequestException as e:
            print(f"[請求例外] {url} {e}", flush=True)
            time.sleep(BACKOFF_BASE * 2 ** attempt)
            continue

        ctype = resp.headers.get("Content-Type", "")
        if resp.status_code == 200 and "json" in ctype:
            try:
                return resp.json()
            except ValueError:
                print(f"[JSON 解析失敗] {url} body={resp.text[:150]!r}", flush=True)
                return None

        print(f"[{resp.status_code}] {ctype} {url} body={resp.text[:150]!r}", flush=True)
        if resp.status_code in (403, 429, 500, 502, 503, 504):
            time.sleep(BACKOFF_BASE * 2 ** attempt)
            continue
        return None  # 404 等不需要重試
    return None


def clean(x):
    """四捨五入到小數 2 位；整數值轉成 int。"""
    x = round(x, 2)
    return int(x) if x == int(x) else x


def unit_price(order):
    return order["platinum"] / (order.get("perTrade") or 1)


def best(orders, pick, match=None):
    """取得最高買價/最低賣價（每單位）。match：只看符合條件的訂單。沒有符合的訂單回傳 0。"""
    if match is not None:
        orders = [o for o in orders if match(o)]
    return clean(pick(unit_price(o) for o in orders)) if orders else 0


def tiers(item):
    """回傳 (0等條件, 滿等條件)；商品沒有等級之分時回傳 (None, None)，兩種價格相同。
    MOD／賦能看等級；遺物 0等=完整、滿等=光輝；阿耶檀識塑像 0等=不鑲星、滿等=全部鑲滿。介於中間的不計價，只算進掛單數。"""
    max_rank = item.get("maxRank")
    if max_rank is not None:
        return (lambda o: o.get("rank") == 0), (lambda o: o.get("rank") == max_rank)
    if "radiant" in (item.get("subtypes") or []):
        return (lambda o: o.get("subtype") == "intact"), (lambda o: o.get("subtype") == "radiant")
    if item.get("maxAmberStars") or item.get("maxCyanStars"):
        full = (item.get("maxAmberStars") or 0, item.get("maxCyanStars") or 0)
        stars = lambda o: (o.get("amberStars") or 0, o.get("cyanStars") or 0)
        return (lambda o: stars(o) == (0, 0)), (lambda o: stars(o) == full)
    return None, None


def catalog_of(items):
    """官方商品清單 → {slug: 要留存核對的欄位}"""
    out = {}
    for x in items:
        i18n = x.get("i18n", {})
        en = (i18n.get("en") or {}).get("name", "")
        r = {"zh": (i18n.get("zh-hant") or {}).get("name") or en, "en": en}
        for k in ("vaulted", "ducats", "maxRank", "baseEndo", "endoMultiplier", "maxAmberStars", "maxCyanStars"):
            if x.get(k) is not None:
                r[k] = x[k]
        out[x["slug"]] = r
    return out


def diff_catalog(old, new):
    """比對兩份商品資料，回傳 [(類型, slug, 商品名, 說明)]"""
    out = [("新增", s, new[s]["zh"], new[s]["en"]) for s in new if s not in old]
    out += [("下架", s, old[s]["zh"], old[s]["en"]) for s in old if s not in new]
    for s in new:
        if s not in old:
            continue
        a, b = old[s], new[s]
        if a["zh"] != b["zh"] or a["en"] != b["en"]:
            out.append(("改名", s, b["zh"], f"原名 {a['zh']} / {a['en']}"))
        if a.get("vaulted") != b.get("vaulted") and b.get("vaulted") is not None:
            out.append(("入庫" if b["vaulted"] else "出庫", s, b["zh"], b["en"]))
    return out


def update_catalog(items, time_str):
    """更新 data/items.json；與上一輪不同的地方接在 data/item_changes.csv 後面。回傳變動筆數。"""
    new = catalog_of(items)
    changes = []
    if os.path.exists(CATALOG):
        with open(CATALOG, encoding="utf-8") as f:
            changes = diff_catalog(json.load(f), new)
    if changes:
        first = not os.path.exists(CHANGES)
        with open(CHANGES, "a", encoding="utf-8-sig" if first else "utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            if first:
                w.writerow(["時間", "類型", "slug", "商品名", "說明"])
            w.writerows([time_str, *c] for c in changes)
    tmp = CATALOG + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:      # 一個商品一行，git 看得出改了哪些
        f.write("{\n" + ",\n".join(json.dumps(s) + ": " + json.dumps(new[s], ensure_ascii=False) for s in sorted(new)) + "\n}\n")
    os.replace(tmp, CATALOG)
    print(f"商品清單變動：{len(changes)} 筆", flush=True)
    for c in changes[:30]:
        print("  ", *c, sep=" | ", flush=True)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"item_changes={len(changes)}\n")
    return len(changes)


def save_snapshot(records, time_str, end_str, total_items, ok_count):
    """把本次抓到的資料原樣存成 gzip JSON（不依賴 Google Sheets，之後網頁直接用）。
    以 slug 當穩定鍵值：遊戲改名時，商品名會變但 slug 不變。"""
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)
    fname = time_str.replace(" ", "_").replace(":", "") + ".json.gz"
    path = os.path.join(SNAPSHOT_DIR, fname)
    payload = {
        "time": time_str,                 # 開始抓取的時間 (UTC+8)，也是這份快照的編號
        "end": end_str,                   # 抓完的時間 (UTC+8)；舊快照沒有這個欄位
        "api_items": total_items,         # 物品清單總數
        "fetched_ok": ok_count,           # 成功抓到的物品數
        "crossplay": True,                # 含其他平台可跨平台交易的掛單；舊快照沒有這個欄位 (只有 PC)
        "fields": ["slug", "zh", "en", "tags", "sell_n", "min0_sell", "minmax_sell",
                   "buy_n", "max0_buy", "maxmax_buy", "zhs"],
        "rows": [[r["slug"], r["name"], r["en"], r["tags"], r["sell_n"], r["min0_sell"],
                  r["minmax_sell"], r["buy_n"], r["max0_buy"], r["maxmax_buy"], r.get("zhs", "")] for r in records],
    }
    tmp = path + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, path)                 # 寫完才改名，避免留下半份檔案
    print(f"💾 快照已存：{path}（{os.path.getsize(path) / 1024:.0f} KB，{len(records)} 筆）", flush=True)


def update_history(ws, values_by_name, time_str, fill=0):
    """在歷史表最右邊新增一欄：第 1 列寫時間，A 欄名稱對應的列寫數值。"""
    from gspread.utils import rowcol_to_a1
    hs_names = ws.col_values(1)[1:]  # A2:A
    if not hs_names:
        print(f"⚠️ 工作表 {ws.title} 的 A 欄沒有商品名，略過")
        return
    hs_dict = {name: idx for idx, name in enumerate(hs_names) if name}

    col = len(ws.row_values(1)) + 1
    if col > ws.col_count:
        ws.add_cols(col - ws.col_count)

    ws.update([[time_str]], range_name=rowcol_to_a1(1, col), value_input_option="RAW")

    column = [fill] * len(hs_names)
    for name, val in values_by_name.items():
        idx = hs_dict.get(name)
        if idx is not None:
            column[idx] = val

    range_str = f"{rowcol_to_a1(2, col)}:{rowcol_to_a1(len(hs_names) + 1, col)}"
    ws.update([[v] for v in column], range_name=range_str, value_input_option="RAW")


def main():
    started = time.time()

    tz = datetime.timezone(datetime.timedelta(hours=8))  # UTC+8
    time_str = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")

    # ---------- 1. 取得所有物品清單 ----------
    data_slug = get_json(f"{API_BASE}/items")
    if not data_slug or "data" not in data_slug:
        sys.exit("❌ 取得物品清單失敗，中止（未修改任何表格）")
    items = data_slug["data"]
    print(f"物品總數: {len(items)}", flush=True)

    # ---------- 2. 逐項抓訂單（全部先存在記憶體） ----------
    records = []
    ok_count = 0
    fail_count = 0
    consecutive_fails = 0

    print("開始抓取商品及價格", flush=True)
    for n, item in enumerate(items, start=1):
        slug = item["slug"]
        i18n = item.get("i18n", {})
        name = (i18n.get("zh-hant") or i18n.get("en") or {}).get("name", slug)
        en_name = (i18n.get("en") or {}).get("name", "")
        zhs_name = (i18n.get("zh-hans") or {}).get("name", "")   # 簡體名稱 (API 有提供才有，用來自動更新語言對照表)
        tags = item.get("tags", [])

        data_item = get_json(f"{API_BASE}/orders/item/{slug}")
        if data_item is None or "data" not in data_item:
            fail_count += 1
            consecutive_fails += 1
            if consecutive_fails >= MAX_CONSECUTIVE_FAILS:
                sys.exit(f"❌ 連續 {consecutive_fails} 個物品失敗，疑似被擋（403/429），中止。"
                         f"尚未修改任何表格。")
            continue

        consecutive_fails = 0
        ok_count += 1

        orders = data_item["data"]
        buy_orders = [o for o in orders if o["type"] == "buy" and o["user"].get("status") == "ingame"]
        sell_orders = [o for o in orders if o["type"] == "sell" and o["user"].get("status") == "ingame"]

        low, high = tiers(item)
        max0_buy, maxmax_buy = best(buy_orders, max, low), best(buy_orders, max, high)
        min0_sell, minmax_sell = best(sell_orders, min, low), best(sell_orders, min, high)

        if max0_buy == 0 and maxmax_buy == 0 and min0_sell == 0 and minmax_sell == 0:
            continue

        records.append({
            "slug": slug, "en": en_name, "name": name, "zhs": zhs_name,
            "sell_n": len(sell_orders), "min0_sell": min0_sell, "minmax_sell": minmax_sell,
            "buy_n": len(buy_orders), "max0_buy": max0_buy, "maxmax_buy": maxmax_buy,
            "tags": tags,
        })

        if n % 100 == 0:
            print(f"進度 {n}/{len(items)}｜成功 {ok_count}｜失敗 {fail_count}｜"
                  f"有掛單 {len(records)}｜{time.time() - started:.0f}s", flush=True)

    end_str = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
    print(f"抓取結束：成功 {ok_count}，失敗 {fail_count}，有掛單 {len(records)}", flush=True)

    # ---------- 3. 資料健全性檢查：不合格就完全不寫入 ----------
    if ok_count / len(items) < MIN_SUCCESS_RATIO or not records:
        sys.exit(f"❌ 成功率過低（{ok_count}/{len(items)}），資料不可信，"
                 f"中止，不寫入快照與試算表")

    # ---------- 3.5 先存快照（網站的唯一資料來源；Sheets 寫入失敗也不會丟資料） ----------
    try:
        save_snapshot(records, time_str, end_str, len(items), ok_count)
    except Exception as e:
        print(f"⚠️ 快照寫入失敗（不影響後續寫入試算表）：{e}", flush=True)

    # ---------- 3.6 官方商品資料與變動提醒 ----------
    try:
        update_catalog(items, time_str)
    except Exception as e:
        print(f"::warning::商品資料更新失敗（不影響快照）：{type(e).__name__}: {e}", flush=True)

    # ---------- 4～5. Google 試算表（可選）----------
    creds_json = os.environ.get("GOOGLE_CREDENTIALS")
    if not creds_json:
        print("ℹ️ 沒有 GOOGLE_CREDENTIALS，略過 Google 試算表，只存快照", flush=True)
        return
    try:
        write_sheets(creds_json, records, time_str, started)
    except Exception as e:
        # 試算表只是舊的備份輸出：寫失敗只發警告，不讓整輪失敗 (快照已經存好)
        print(f"::warning::寫入 Google 試算表失敗（快照已存好，不影響網站）：{type(e).__name__}: {e}", flush=True)


def write_sheets(creds_json, records, time_str, started):
    """把本輪資料寫進名為 WFM 的 Google 試算表：「匯入」分頁 + 8 張歷史分頁。"""
    import gspread
    from google.oauth2.service_account import Credentials
    print("✅ 成功讀到 GOOGLE_CREDENTIALS，長度:", len(creds_json), flush=True)
    scopes = ["https://www.googleapis.com/auth/spreadsheets",
              "https://www.googleapis.com/auth/drive"]
    creds = Credentials.from_service_account_info(json.loads(creds_json), scopes=scopes)
    sh = gspread.authorize(creds).open("WFM")

    # ---------- 4. 寫入「匯入」表 ----------
    worksheet = sh.worksheet("匯入")
    worksheet.clear()
    header = ["名稱", "賣單數量", "0等最低賣價", "滿等最低賣價",
              "買單數量", "0等最高買價", "滿等最高買價", "標籤", time_str]
    rows = [[r["name"], r["sell_n"], r["min0_sell"], r["minmax_sell"],
             r["buy_n"], r["max0_buy"], r["maxmax_buy"]] + r["tags"] for r in records]

    worksheet.append_rows([header], value_input_option="RAW")
    chunk = 500
    for s in range(0, len(rows), chunk):
        worksheet.append_rows(rows[s:s + chunk], value_input_option="RAW")
        print(f"✅ 已寫入 {min(s + chunk, len(rows))}/{len(rows)} 筆", flush=True)
    print("匯入商品及價格結束", flush=True)

    # ---------- 5. 歷史資料 ----------
    print("開始匯入歷史資料庫", flush=True)

    def by_name(key):
        return {r["name"]: r[key] for r in records}

    def spread(sell_key, buy_key):
        out = {}
        for r in records:
            s, b = r[sell_key], r[buy_key]
            out[r["name"]] = clean(s - b) if s > 0 and b > 0 else ""
        return out

    history_jobs = [
        ("歷史賣單價格(0等)", by_name("min0_sell"), 0, "0等賣單價格"),
        ("歷史賣單價格(滿等)", by_name("minmax_sell"), 0, "滿等賣單價格"),
        ("歷史買單價格(0等)", by_name("max0_buy"), 0, "0等買單價格"),
        ("歷史買單價格(滿等)", by_name("maxmax_buy"), 0, "滿等買單價格"),
        ("歷史賣單數量", by_name("sell_n"), 0, "賣單數量"),
        ("歷史買單數量", by_name("buy_n"), 0, "買單數量"),
        ("歷史價差(0等)", spread("min0_sell", "max0_buy"), "", "0等價差"),
        ("歷史價差(滿等)", spread("minmax_sell", "maxmax_buy"), "", "滿等價差"),
    ]

    for sheet_name, values, fill, label in history_jobs:
        update_history(sh.worksheet(sheet_name), values, time_str, fill=fill)
        print(f"已寫入 {time_str} 的{label}", flush=True)
        time.sleep(1.5)  # 避免 Google Sheets 寫入配額（每分鐘 60 次）

    print(f"結束匯入今日歷史資料，總耗時 {time.time() - started:.0f}s", flush=True)


if __name__ == "__main__":
    main()