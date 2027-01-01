#!/usr/bin/env python3
"""由 爬蟲快照 + 手動維護表 (manual/) 產生網站用的 site/data.js、site/history.js 與 site/snaps/ (歷次快照)。
用法 (在 repo 根目錄): python3 scripts/build_site.py
不再需要 Google 試算表。"""
import csv, glob, gzip, json, os, re, subprocess, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from opencc import OpenCC
from wfm_core import Store, read_legacy, read_snapshots
import pages as P
import riven

MANUAL = os.path.join(ROOT, 'manual'); SNAP = os.path.join(ROOT, 'data', 'snapshots')
LEGACY = os.path.join(ROOT, 'legacy'); OUTD = os.path.join(ROOT, 'site')
DAILY_BUG = '--compat-daily' in sys.argv      # 還原試算表舊行為(日=週中位數)，僅供比對
EV_BUG = '--compat-ev' in sys.argv

# ---- 歷史資料 ----
KIND_FILES = {'sell_n': 'sell_n', 'sell0': 'sell0', 'sellmax': 'sellmax', 'buy_n': 'buy_n', 'buy0': 'buy0', 'buymax': 'buymax'}
legacy = {}
for k in KIND_FILES:
    f = os.path.join(LEGACY, k + '.csv.gz')
    if os.path.exists(f):
        legacy[k] = f
alias = {}
_al = os.path.join(MANUAL, 'name_aliases.csv')
if os.path.exists(_al):
    for r in list(csv.reader(open(_al, encoding='utf-8-sig')))[1:]:
        if len(r) >= 2 and r[0].strip() and r[1].strip(): alias[r[0].strip()] = r[1].strip()
snaps = read_snapshots(SNAP)
if not snaps: sys.exit('找不到任何快照 (data/snapshots/*.json.gz)')
store = Store(read_legacy(legacy) if legacy else None, snaps, alias)
today = dt.date(*map(int, re.match(r'(\d{4})-(\d{2})-(\d{2})', snaps[-1]['time']).groups()))
cx = P.Ctx(store, MANUAL, today, daily_bug=DAILY_BUG, alias=alias)
latest = snaps[-1]

# ---- 各分頁 ----
def price_pages(cx, latest):
    """所有列出價格的頁面。這週和上週 (網站的「比」按鈕) 用同一套算法，只差在看到哪一天為止的快照"""
    rep, endo, plain, exch = P.page_rep(cx), P.page_endo(cx, latest['rows']), P.page_plain(cx), P.page_exchange(cx)
    nw = P.page_pick(cx, '午夜電波', 'nw', '午夜電波', '電波幣')
    baro = P.page_pick(cx, "Baro Ki'Teer", 'baro', "Baro Ki'Teer", '杜卡德金幣')
    arc = P.page_arcane_like(cx, 'augment', 'arc', '賦能組合包', ev_bug=EV_BUG)
    box = P.page_arcane_like(cx, 'vault', 'box', '儲藏箱', ev_bug=EV_BUG, exchange=False)
    rnd = P.page_arcane_like(cx, 'rounds', 'round', '任務獎勵', exchange=False)
    rnd['blocks'][0]['find'] = True      # 來源很多，網頁改用打字搜尋挑選
    enm = P.page_enemy(cx)
    pg = {'rep': rep, 'endo': endo, 'plain': plain, 'exch': exch, 'arc': arc}
    return [P.page_highlight(cx, latest['rows']), P.page_newitems(cx, latest['rows']), P.page_overview(pg), P.page_source(cx), rep, endo, plain, box, rnd, enm, exch, arc,
            P.page_prime(cx, latest['rows']), nw, baro]
now_pages = price_pages(cx, latest)
_by = {p['id']: p for p in now_pages}
endo, plain, exch, arc, baro = (_by[k] for k in ('endo', 'plain', 'exch', 'arc', 'baro'))
snap_names, snap_rows = P.snapshot_files(cx, snaps)
riven_pages, riven_data, riven_lang = riven.build(ROOT)      # 紫卡：data/riven/ (WFM_Rivens.py 每天抓)
pages = [*now_pages, *riven_pages, P.page_snapshot(snap_names, [t for t, _ in reversed(snap_rows)])]
# 以 週/日 為單位的分頁：標上 g，網站的「週／日」按鈕就能切換顯示
for _p, _m in ((endo, {'db': '日', 'ds': '日', 'vd': '日', 'wb': '週', 'ws': '週', 'vw': '週'}), (exch, {'w1': '週', 'w2': '週', 'd1': '日', 'd2': '日'}),
               (plain, {'pr': '週', 'prd': '日'}), (arc, {'rk': '週', 'rkd': '日'})):
    for _b in _p['blocks']:
        if _b['id'] in _m: _b['g'] = _m[_b['id']]

# ---- 語言 (繁/簡/英) ----
def load_csv(p): return list(csv.reader(open(p, encoding='utf-8-sig')))
LT = {}
for row in load_csv(os.path.join(MANUAL, 'lang_table.csv'))[1:]:
    t_, s_, e_ = (row + ['', '', ''])[:3]
    t_, s_, e_ = t_.strip(), s_.strip(), e_.strip()
    if t_: LT.setdefault(t_, (s_ or t_, e_ or t_))
for row in load_csv(os.path.join(MANUAL, 'src_names.csv'))[1:]:
    if row and row[0].strip() and row[0].strip() not in LT:
        LT[row[0].strip()] = ((row + ['', ''])[1].strip() or row[0].strip(), (row + ['', '', ''])[2].strip() or row[0].strip())
# ---- 語言對照表：只認 lang_table.csv，不自動翻譯 (不用 OpenCC 轉商品名) ----
# 快照裡有、但表上沒有的商品名：簡體與英文先沿用繁體原文，並列入待處理清單，由你補進 lang_table.csv
t2s_cc = OpenCC('t2s')  # 只用於下面的介面文字逐字轉換，不用於商品名
lang_missing = []
for r in snaps[-1]['rows']:
    zh = (r[1] or '').strip()
    if zh and zh not in LT:
        LT[zh] = (zh, zh); lang_missing.append(zh)
print(f'語言對照表：{len(LT) - len(lang_missing)} 筆 (全部來自 lang_table.csv / src_names.csv)｜最新快照有、表上沒有 {len(lang_missing)} 筆')
LS = {t: v[0] for t, v in LT.items()}; LE = {t: v[1] for t, v in LT.items()}
SE = {}
for t, (s_, e_) in LT.items(): SE.setdefault(s_, e_)
for t, (s_, e_) in riven_lang.items():      # 紫卡的武器、詞條名稱用官方翻譯；對照表已有的以對照表為準
    LS.setdefault(t, s_); LE.setdefault(t, e_)
chars = set()
def walk(o):
    if isinstance(o, str): chars.update(o)
    elif isinstance(o, list): [walk(x) for x in o]
    elif isinstance(o, dict): [walk(v) for v in o.values()]
walk(pages); walk(riven_data)
chars.update(open(os.path.join(OUTD, 'index.html'), encoding='utf-8').read())   # 介面文字 (index.html 內的字串) 也要有簡體對照
t2s_chars = {}
for ch in chars:
    if ord(ch) < 0x2E80: continue
    s = t2s_cc.convert(ch)
    if s != ch: t2s_chars[ch] = s
UI_S = {'虛空塵': '荧尘', '釘選': '固定', '取消釘選': '取消固定'}      # 介面用詞：簡體的固定叫法 (不是逐字轉換出來的「虚空尘」)
# 商品名 → warframe.market 的商品代號，網頁用來把商品名連到商品頁 (以最新快照為準，沒有掛單的用官方商品清單補)
slugs = {}
_f = os.path.join(ROOT, 'data', 'items.json')
if os.path.exists(_f):
    for _s, _i in json.load(open(_f, encoding='utf-8')).items(): slugs[cx.n((_i.get('zh') or '').strip())] = _s
for r in latest['rows']: slugs[cx.n((r[1] or '').strip())] = r[0]
slugs.pop('', None)
# 賦能升滿總共要幾個相同的 0等 (含被升級的那一個)：每升一級多用一個，共 (R+1)(R+2)/2 個，5 級 21、3 級 10 (wiki Arcane Enhancement)。
# 怪奇系列 MOD 也有 arcane_enhancement 標籤，但它是用內融核心升級的 MOD，要排除
_rank = {(_i.get('zh') or '').strip(): _i.get('maxRank') for _i in json.load(open(_f, encoding='utf-8')).values()} if os.path.exists(_f) else {}
copies = {}
for s in snaps:
    for r in s['rows']:
        n = (r[1] or '').strip()
        if 'arcane_enhancement' in r[3] and 'mod' not in r[3] and _rank.get(n): copies[cx.n(n)] = (_rank[n] + 1) * (_rank[n] + 2) // 2
data = {'pages': pages, 'riven': riven_data, 'slug': slugs, 'copies': copies, 'snapEnd': {s['time']: s['end'] for s in snaps if s.get('end')}, 'cond': P.read_conditions(cx), 't2s_terms': {**{t: s for t, s in LS.items() if t != s}, **UI_S}, 't2s_chars': t2s_chars,
        'e_terms': {t: e for t, e in LE.items() if t != e}, 'se_terms': {s_: e for s_, e in SE.items() if s_ != e}}
os.makedirs(OUTD, exist_ok=True)
# ---- 快照紀錄：每份快照一個檔，網頁選到才載入 ----
SNAPD = os.path.join(OUTD, 'snaps'); os.makedirs(SNAPD, exist_ok=True)
for f in glob.glob(os.path.join(SNAPD, '*.js')): os.remove(f)
for t, rows_ in snap_rows:
    with open(os.path.join(SNAPD, re.sub(r'\D', '', t) + '.js'), 'w', encoding='utf-8') as f:
        f.write(f'(window.WFM_SNAPS=window.WFM_SNAPS||{{}})[{json.dumps(t)}]=' + json.dumps(rows_, separators=(',', ':')) + ';')
with open(os.path.join(OUTD, 'data.js'), 'w', encoding='utf-8') as f:
    f.write('window.WFM_DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';')
print('data.js', os.path.getsize(os.path.join(OUTD, 'data.js')) // 1024, 'KB', '| 快照', len(snaps), '| 最新', latest['time'])

# ---- 上週資料：網頁按「比」才載入。把快照截到 7 天前，用同一套算法重算每一頁 ----
WEEK = dt.timedelta(days=7)
old_snaps = [s for s in snaps if dt.date.fromisoformat(s['time'][:10]) <= today - WEEK]
prev = {'b': {}}
if old_snaps:
    old_day = dt.date.fromisoformat(old_snaps[-1]['time'][:10])
    old_cx = P.Ctx(Store(read_legacy(legacy) if legacy else None, old_snaps, alias), MANUAL, old_day, daily_bug=DAILY_BUG, alias=alias)
    prev.update(time=old_snaps[-1]['time'], now=[str(today - WEEK), str(today)], old=[str(old_day - WEEK), str(old_day)])
    for p_ in price_pages(old_cx, old_snaps[-1]):
        for b_ in p_['blocks']:
            for x_ in b_.get('panes', [b_]):
                prev['b'][p_['id'] + '|' + x_['id']] = {k: x_[k] for k in ('rows', 'cand') if k in x_}
    # 上週有、最新快照已經沒有的商品：附上現在的 [週 6 欄, 日 6 欄] (買單數, 賣單數, 買0, 賣0, 買滿, 賣滿)，「減」的列要寫現況；最新快照沒有 = 沒人掛單 = 0
    live = {cx.n((r[1] or '').strip()) for r in latest['rows']}
    gone = {v for b_ in prev['b'].values() for r in b_['rows'] for v in r if isinstance(v, str) and v in old_cx.S.val['sell0']} - live
    prev['cur'] = {n: [v or 0 for v in cx.weekly(n)[:6]] + [0] * 6 for n in sorted(gone)}
with open(os.path.join(OUTD, 'prev.js'), 'w', encoding='utf-8') as f:
    f.write('window.WFM_PREV=' + json.dumps(prev, ensure_ascii=False, separators=(',', ':')) + ';')
print('prev.js', os.path.getsize(os.path.join(OUTD, 'prev.js')) // 1024, 'KB', '| 上週資料到', prev.get('time', '無'))

# ---- 待處理清單 ----
api_names = {r[1] for r in latest['rows']}
todo = []
unclass = sorted(n for n in api_names if n not in cx.sources or not any(cx.sources[n]))
if unclass: todo.append('【尚未分類入手方式的新商品】 請加到 manual/source_class.csv\n' + '\n'.join('  ' + n for n in unclass))
if lang_missing: todo.append('【語言對照表 lang_table.csv 沒有的商品 (簡體／英文暫用繁體原文)】\n' + '\n'.join('  ' + n for n in sorted(set(lang_missing))))
missing = {}
def chk(label, names):
    bad = sorted({n for n in names if n and n not in api_names and n not in alias.values() and n not in store.val['sell0']})
    if bad: missing[label] = bad
chk('reputation.csv', [cx.n(r[0]) for r in P.readcsv(os.path.join(MANUAL, 'reputation.csv')) if r[1].strip()])
for fn in ('plains', 'exchange', 'augment', 'vault', 'rounds', 'enemies', 'nightwave_baro'):
    chk(fn + '.csv', [cx.n(r[1]) for r in P.readcsv(os.path.join(MANUAL, fn + '.csv'))])
for _pid in ('hl', 'prime', 'nw', 'baro'):      # 作者發布的清單：只檢查最新一份，舊紀錄裡下架的商品不用處理
    for _a in P.read_author_picks(cx, _pid)[:1]: chk(f'picks/{_pid}/{_a["week"]}', _a['names'])
_nd = [r[1] for r in baro['blocks'][0]['rows'] if not r[3]]
if _nd: todo.append('【虛空商人沒有「上次帶來」日期的商品】 執行 python scripts/update_baro.py 更新 manual/baro_last.csv\n' + '\n'.join('  ' + n for n in _nd))
# 官方商品資料 (爬蟲每輪更新)：近 8 天的變動，以及和手動表不一致的地方
_f = os.path.join(ROOT, 'data', 'item_changes.csv')
if os.path.exists(_f):
    _new = [r for r in load_csv(_f)[1:] if len(r) >= 5 and (today - dt.date.fromisoformat(r[0][:10])).days <= 8]
    if _new: todo.append('【近 8 天市場網站的商品變動】 改名的請加到 manual/name_aliases.csv\n' + '\n'.join(f'  {r[0][:10]} {r[1]}：{r[3]} ({r[4]})' for r in _new))
_f = os.path.join(ROOT, 'data', 'items.json')
if os.path.exists(_f):
    todo += P.check_official(cx, json.load(open(_f, encoding='utf-8')), copies)
todo += riven.todo(ROOT, today)
for k, v in missing.items():
    todo.append(f'【{k} 裡找不到的商品名 (改名或已下架?)】\n' + '\n'.join('  ' + n for n in v))
with open(os.path.join(OUTD, '待處理清單.txt'), 'w', encoding='utf-8') as f:
    f.write(('\n\n'.join(todo) if todo else '沒有待處理項目') + '\n')
print('待處理清單:', '無' if not todo else f'{len(unclass)} 個未分類, ' + ', '.join(f'{k} {len(v)}' for k, v in missing.items()))

# ---- history.js ----
cmd = [sys.executable, '-I', os.path.join(HERE, 'build_history.py'), '--snap', SNAP, '--days', '45', '--out', os.path.join(OUTD, 'history.js')]
for opt, k in (('--sell0', 'sell0'), ('--sellmax', 'sellmax'), ('--buy0', 'buy0'), ('--buymax', 'buymax'), ('--cnt-buy', 'buy_n'), ('--cnt-sell', 'sell_n')):
    if k in legacy: cmd += [opt, legacy[k]]
subprocess.run(cmd, check=True)
