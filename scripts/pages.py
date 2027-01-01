"""由 manual/*.csv + 歷史(Store) 算出各分頁的 blocks (與 build_data.py 原本的輸出格式相同)。"""
import csv, datetime as dt, os, re
from wfm_core import Store

def rn(x):
    if x is None: return None
    x = float(x); x = round(x + (1e-12 if x >= 0 else -1e-12), 3)
    return int(x) if x == int(x) else x

def readcsv(path, header=True):
    rows = list(csv.reader(open(path, encoding='utf-8-sig')))
    return rows[1:] if header else rows

def num(t):
    t = (t or '').strip().replace(',', '')
    if t == '': return None
    try: return rn(float(t))
    except ValueError: return t

def numf(t):
    """不四捨五入的數字(機率等需要完整精度)"""
    t = (t or '').strip().replace(',', '')
    if t == '': return None
    try: return float(t)
    except ValueError: return t

def div(a, b):
    """試算表的 IFERROR(a/b,"")：任何一邊空白/文字、或除以 0 → None"""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or b == 0: return None
    return a / b

class Ctx:
    def __init__(self, store, manual, today, daily_bug=False, alias=None):
        self.S, self.M, self.today, self.daily_bug = store, manual, today, daily_bug
        self.alias = alias or {}
        self._w, self._d = {}, {}
        self.sources = {}                       # 商品名 -> [入手方式1..9] (第一筆為準，同 VLOOKUP)
        self.tags = {}
        for r in readcsv(os.path.join(manual, 'source_class.csv')):
            n = self.n(r[0].strip())
            if n and n not in self.sources:
                self.sources[n] = [x.strip() for x in r[7:]] + [''] * max(0, 9 - len(r[7:]))
                self.tags[n] = [x.strip() for x in r[1:7]]
    def n(self, name):
        """舊名稱/暫代名稱 → 現行名稱 (name_aliases.csv)"""
        return self.alias.get(name, name)
    # 順序：買單數, 賣單數, 最高買0, 最低賣0, 最高買滿, 最低賣滿, 價差0, 價差滿
    KINDS = ['buy_n', 'sell_n', 'buy0', 'sell0', 'buymax', 'sellmax', 'spread0', 'spreadmax']
    def weekly(self, name):
        if name not in self._w:
            ok = name in self.S.val['sell0']
            self._w[name] = [rn(self.S.weekly(name, k, self.today)) if ok else None for k in self.KINDS]
        return self._w[name]
    def daily(self, name):
        if self.daily_bug: return self.weekly(name)
        if name not in self._d:
            ok = name in self.S.val['sell0']
            self._d[name] = [rn(self.S.latest(name, k)) if ok else None for k in self.KINDS]
        return self._d[name]

def first(rows, key):
    for r in rows:
        if r[0] == key: return r
    return None

# ---------------- 聲望 ----------------
def page_rep(cx):
    rows, grp, items, price = [], None, [], {}
    for r in readcsv(os.path.join(cx.M, 'reputation.csv')):
        a, b, c = r[0].strip(), num(r[1]), num(r[2])
        if a and r[1].strip() == '' and r[2].strip() == '': grp = a; continue
        a = cx.n(a)
        if not a: continue
        w = cx.weekly(a)
        # 欄: 商品名, 聲望, 倍數, 買單數, 賣單數, 最高買0, 最低賣0, 最高買滿, 最低賣滿, 價差0, 價差滿, L, M
        buy_n, sell_n, buy0, sell0, buymax, sellmax, sp0, spm = w
        L = div(b, buy0); M = div(b * c if isinstance(b, (int, float)) and isinstance(c, (int, float)) else None, buymax)
        d = cx.daily(a)
        Ld = div(b, d[2]); Md = div(b * c if isinstance(b, (int, float)) and isinstance(c, (int, float)) else None, d[4])
        rows.append([grp, a, b, c, buy_n, sell_n, buy0, sell0, buymax, sellmax, sp0, spm, rn(L), rn(M)] + list(d) + [rn(Ld), rn(Md)])
        items.append((a, rn(L), rn(M), rn(Ld), rn(Md)))
        price[a] = ((buy0, sell0), (buymax, sellmax), (d[2], d[3]), (d[4], d[5]))      # 與 items 的 1～4 欄對應：(最高買, 最低賣)
    hdr = ['商品名', '聲望', '額外倍數(滿等)', '掛買單總數', '掛賣單總數', '最高買(0等)', '最低賣(0等)', '最高買(滿等)', '最低賣(滿等)', '價差(0等)', '價差(滿等)', '每白金聲望(0等)', '每白金聲望(滿等)']
    cols_ = [{'l': '聲望來源'}] + [({'l': h} if i < 3 else {'l': h, 'g': '週', 'grp': '週(上週中位數)'}) for i, h in enumerate(hdr)]
    cols_ += [{'l': h, 'g': '日', 'grp': '日(最新一天)'} for h in hdr[3:]]
    main = {'id': 'main', 'title': '商品明細(依聲望來源)', 'cols': cols_, 'rows': rows, 'groupCol': 0, 'key': [12, 13]}
    # 只保留 manual/rep_sources.csv 列出的入手方式 (檔案不存在或是空的就不過濾)
    allow = set()
    fp = os.path.join(cx.M, 'rep_sources.csv')
    if os.path.exists(fp):
        allow = {r[0].strip() for r in readcsv(fp) if r and r[0].strip()}
    def pick(n):
        """商品 n 的入手方式：取前三個裡第一個在名單內的；名單內都沒有 → None (這個商品不放進排行)"""
        ss = [s for s in cx.sources.get(n, [''] * 9)[:3] if s]
        if not allow: return ss[0] if ss else None
        for s in ss:
            if s in allow: return s
        return None
    def rank(idx):
        first_row = {}
        for it in items:
            first_row.setdefault(it[0], it[idx])
        names = []
        seen = set()
        for it in items:
            if it[idx] is not None and it[0] not in seen: seen.add(it[0]); names.append(it[0])
        names.sort(key=lambda n: (first_row[n] is None, first_row[n] if first_row[n] is not None else 0))
        out = []
        for n in names:
            s = pick(n)
            if allow and s is None: continue
            out.append([n, first_row[n], s, *price[n][idx - 1]])
        return out
    def best(rk):
        """各入手方式最佳：V,W,X 三欄的來源，各取該來源中最小值對應的第一個商品"""
        order, seen = [], set()
        srcs = [(n, [s if (not allow or s in allow) else '' for s in cx.sources.get(n, [''] * 9)[:3]]) for n, *_ in rk]
        for col in range(3):
            for n, s in srcs:
                if s[col] and s[col] not in seen: seen.add(s[col]); order.append(s[col])
        val = {n: v for n, v, *_ in rk}; pr = {r[0]: r[3:] for r in rk}
        out, cand = [], {}
        for src in order:
            m = min(val[n] for n, s in srcs if src in s)
            name = None
            lst, got = [], set()
            for col in range(3):
                for n, s in srcs:
                    if s[col] == src and n not in got: got.add(n); lst.append([val[n], n, *pr[n]])      # 候選清單 (同值時的先後順序同上)
                    if s[col] == src and val[n] == m and name is None: name = n
            out.append([src, m, name, *pr[name]]); cand[src] = lst
        return out, cand
    r0, r1 = rank(1), rank(2)
    r0d, r1d = rank(3), rank(4)
    def blkr(id_, title, labels, rows_, g='週'):
        cand = None
        if isinstance(rows_, tuple): rows_, cand = rows_          # 各入手方式最佳：附上候選清單，網站套用篩選時重新選出第一名
        d = {'id': id_, 'title': title, 'cols': [{'l': l} for l in labels], 'rows': rows_, 'groupCol': None, 'key': [1], 'g': g}
        if cand is not None: d['cand'] = cand
        return d
    b = [main,
         blkr('r0', '週 每白金聲望排行 (最高買單 0等)', ['名稱', '每白金/聲望', '入手方式', '最高買(0等)', '最低賣(0等)'], r0),
         blkr('r1', '週 每白金聲望排行 (最高買單 滿等)', ['名稱', '每白金/聲望', '入手方式', '最高買(滿等)', '最低賣(滿等)'], r1),
         blkr('s0', '週 各入手方式最佳 (0等)', ['入手方式', '每白金/聲望', '名稱', '最高買(0等)', '最低賣(0等)'], best(r0)),
         blkr('s1', '週 各入手方式最佳 (滿等)', ['入手方式', '每白金/聲望', '名稱', '最高買(滿等)', '最低賣(滿等)'], best(r1)),
         blkr('r0d', '日 每白金聲望排行 (最高買單 0等)', ['名稱', '每白金/聲望', '入手方式', '最高買(0等)', '最低賣(0等)'], r0d, '日'),
         blkr('r1d', '日 每白金聲望排行 (最高買單 滿等)', ['名稱', '每白金/聲望', '入手方式', '最高買(滿等)', '最低賣(滿等)'], r1d, '日'),
         blkr('s0d', '日 各入手方式最佳 (0等)', ['入手方式', '每白金/聲望', '名稱', '最高買(0等)', '最低賣(0等)'], best(r0d), '日'),
         blkr('s1d', '日 各入手方式最佳 (滿等)', ['入手方式', '每白金/聲望', '名稱', '最高買(滿等)', '最低賣(滿等)'], best(r1d), '日')]
    return {'id': 'rep', 'name': '以聲望為基準的項目表', 'layout': 'tabs', 'blocks': b}

# ---------------- 共用 ----------------
def rank_desc(rows, ci, vi, si=None):
    """sort({FILTER(名稱, 值<>"", 值<>0), FILTER(值,...)}, 值, 0) → 由大到小(穩定排序)"""
    out = [[r[ci], r[vi]] + ([r[si]] if si is not None else []) for r in rows if isinstance(r[vi], (int, float)) and r[vi] != 0]
    out.sort(key=lambda x: -x[1])      # si：多帶一欄「來源」，排行表不會只有兩欄太空
    return out

def item_row(cx, src, name):
    w, d = cx.weekly(name), cx.daily(name)
    return [src, name] + w + d          # idx: 2..9 週, 10..17 日 (買單數,賣單數,買0,賣0,買滿,賣滿,價差0,價差滿)

BASE = ['掛買單總數', '掛賣單總數', '最高買(0等)', '最低賣(0等)', '最高買(滿等)', '最低賣(滿等)', '價差(0等)', '價差(滿等)']
def base_cols():
    c = [{'l': '來源', 'g': None, 'grp': None}, {'l': '商品名', 'g': None, 'grp': None}]
    for l in BASE: c.append({'l': l, 'g': '週', 'grp': '週(上週中位數)'})
    for l in BASE: c.append({'l': l, 'g': '日', 'grp': '日(最新一天)'})
    return c
def col(l, g=None, grp=None): return {'l': l, 'g': g, 'grp': grp}
def panes(id_, title, defs):
    return {'id': id_, 'title': title, 'panes': [{'id': f'{id_}_{i}', 'title': f'{title} · {sub}', 'cols': [{'l': l} for l in labs], 'rows': rows, 'groupCol': None, 'key': [1]} for i, (rows, labs, sub) in enumerate(defs)]}

# ---------------- 平原 ----------------
def page_plain(cx):
    items = [item_row(cx, r[0].strip(), cx.n(r[1].strip())) for r in readcsv(os.path.join(cx.M, 'plains.csv')) if r[1].strip()]
    main = {'id': 'main', 'title': '商品明細', 'cols': base_cols(), 'rows': items, 'groupCol': 0}
    lab = ['商品名', '價格', '來源']
    pr = panes('pr', '週 平原資源價格', [(rank_desc(items, 1, 4, 0), lab, '0等'), (rank_desc(items, 1, 6, 0), lab, '滿等')])
    prd = panes('prd', '日 平原資源價格', [(rank_desc(items, 1, 12, 0), lab, '0等'), (rank_desc(items, 1, 14, 0), lab, '滿等')])
    return {'id': 'plain', 'name': '平原資源相關', 'layout': 'tabs', 'blocks': [main, pr, prd]}

# ---------------- 兌換 ----------------
def page_exchange(cx):
    res = [r for r in readcsv(os.path.join(cx.M, 'exchange_resource.csv'), header=True) if r and r[0].strip()]
    per_hr = {}
    for r in res: per_hr.setdefault(r[0].strip(), num(r[4]))
    res_rows = [[x.strip() if not num(x) in (None,) and isinstance(num(x), str) else num(x) for x in (r + [''] * 6)[:6]] for r in res]
    rows = []
    for r in readcsv(os.path.join(cx.M, 'exchange.csv')):
        if not r[1].strip(): continue
        it = item_row(cx, r[0].strip(), cx.n(r[1].strip())); S, T = numf(r[2]), numf(r[3])
        ph = per_hr.get(r[0].strip())
        E, G, M, O = it[4], it[6], it[12], it[14]
        mul = lambda a, b: (a * b) if isinstance(a, (int, float)) and isinstance(b, (int, float)) else None
        rows.append(it + [S, T, rn(div(E, S)), rn(div(G, T)), rn(mul(div(ph, S), E)), rn(mul(div(ph, T), G)), rn(div(M, S)), rn(div(O, T)), rn(mul(div(ph, S), M)), rn(mul(div(ph, T), O))])
    cols = base_cols() + [col('需兌換數(0等)'.replace('需兌換數(0等)', '0等'), None, '需兌換數'), col('滿等', None, '需兌換數'),
        col('0等', '週', '週 價格/兌換數'), col('滿等', '週', '週 價格/兌換數'), col('0等', '週', '週 價格/每小時'), col('滿等', '週', '週 價格/每小時'),
        col('0等', '日', '日 價格/兌換數'), col('滿等', '日', '日 價格/兌換數'), col('0等', '日', '日 價格/每小時'), col('滿等', '日', '日 價格/每小時')]
    main = {'id': 'main', 'title': '商品明細', 'cols': cols, 'rows': rows, 'groupCol': 0}
    items = {'id': 'items', 'title': '兌換物資源效率', 'cols': [{'l': h} for h in ['兌換物', '名稱', '一輪平均可獲得', '一小時可打幾輪', '一小時平均獲得', '備註']], 'rows': res_rows, 'groupCol': None}
    b = [main, items]
    for id_, t, (a, c), unit in (('w1', '週 價格/兌換數 排行', (20, 21), '價格/每兌換'), ('w2', '週 價格/每小時 排行', (22, 23), '價格/每小時'), ('d1', '日 價格/兌換數 排行', (24, 25), '價格/每兌換'), ('d2', '日 價格/每小時 排行', (26, 27), '價格/每小時')):
        lab = ['商品名', unit, '來源']
        b.append(panes(id_, t, [(rank_desc(rows, 1, a, 0), lab, '0等'), (rank_desc(rows, 1, c, 0), lab, '滿等')]))
    return {'id': 'exch', 'name': '兌換', 'layout': 'tabs', 'blocks': b}

# ---------------- 午夜電波 / Baro ----------------
def baro_last(cx):
    """虛空商人上次帶來每樣商品的日期 {商品名: 'YYYY-MM-DD' 或 '每次都有'}。
    先看作者發布的清單 (manual/picks/baro/)：清單上的商品算那一週星期五帶來。清單沒有的，用 WIKI 抓下來的 manual/baro_last.csv。
    兩邊都有時取較新的那天，免得漏發布一次清單後日期停在舊的。"""
    f = os.path.join(cx.M, 'baro_last.csv')
    out = {cx.n(r[0].strip()): r[2].strip() for r in readcsv(f) if len(r) > 2 and r[2].strip()} if os.path.exists(f) else {}
    known = {d for d in out.values() if d[:2] == '20'}
    ref = dt.date.fromisoformat(max(known)) if known else None
    prev = None
    for a in reversed(read_author_picks(cx, 'baro')):      # 舊的在前
        names = set(a['names'])
        if names == prev: continue                         # 和上一份一樣 = 沿用上次的勾選，不是新帶來的
        prev = names
        week = dt.date.fromisoformat(a['week']); fri = week + dt.timedelta(days=(4 - week.weekday()) % 7)
        m = re.match(r'(\d\d)(\d\d)-(\d\d)', a['at'])
        if m:       # 星期五 21:00 (台灣) 前發布的，商人這週還沒到，往回找上一次來的星期五 (每兩週一次)
            mo, da, hh = map(int, m.groups())
            at = dt.datetime(week.year + (mo < week.month), mo, da, hh)
            if at < dt.datetime(fri.year, fri.month, fri.day, 21):
                fri -= dt.timedelta(days=7)
                while ref and fri.isoformat() not in known and (ref - fri).days % 14: fri -= dt.timedelta(days=7)
        d = fri.isoformat()
        for n in names:
            if out.get(n, '') < d: out[n] = d              # '每次都有' 排在數字後面，不會被蓋掉
    return out

def page_pick(cx, src, pid, name, unit):
    out = []; last = baro_last(cx) if pid == 'baro' else None
    for r in readcsv(os.path.join(cx.M, 'nightwave_baro.csv')):
        if r[0].strip() != src or not r[1].strip(): continue
        cost = numf(r[2]); it = item_row(cx, src, cx.n(r[1].strip()))
        ratio = lambda v: round(v / cost, 4) if (isinstance(v, (int, float)) and cost) else None
        row = [src, it[1], cost] + ([last.get(it[1])] if last is not None else [])
        for off in (2, 10):
            row += it[off:off + 6] + [ratio(it[off + 2]), ratio(it[off + 4])]
        out.append(row)
    cols = [{'l': '來源', 'g': None, 'grp': None, 'hid': True}, {'l': '商品名', 'g': None, 'grp': None}, {'l': '花費(' + unit + ')', 'g': None, 'grp': None}]
    if last is not None: cols.append({'l': '上次帶來', 'g': None, 'grp': None, 'ago': True})     # 網頁會在日期後面加上距今天數
    for gk, grp in (('週', '週(上週中位數)'), ('日', '日(最新一天)')):
        for l in ('掛買單總數', '掛賣單總數', '最高買(0等)', '最低賣(0等)', '最高買(滿等)', '最低賣(滿等)', '白金/每' + unit + '(0等)', '白金/每' + unit + '(滿等)'):
            cols.append({'l': l, 'g': gk, 'grp': grp})
    ord_ = {'ord': [0, 1, 3, 2] + list(range(4, len(cols)))} if last is not None else {}     # 顯示順序：文字欄 (商品名、上次帶來) 靠在一起，花費放後面
    return {'id': pid, 'name': name, 'pick': add_author(cx, pid, {'keep': True, 'unit': unit}, out), 'blocks': [{'id': 'main', 'title': name, 'cols': cols, 'rows': out, 'groupCol': None, **ord_}]}

# ---------------- 賦能組合包 / 儲藏箱 ----------------
# ---------------- 本週重點（全商品可挑選，做法同午夜電波） ----------------
def read_author_picks(cx, pid):
    """作者發布的清單紀錄：manual/picks/<頁面id>/ 的 .txt，檔名開頭是週起始日，一行一個商品名，順序照檔案。
    同一週有多個檔案時只留檔名排序最後的那個。回傳 [{'week', 'names'}, ...]，新的在前。"""
    d = os.path.join(cx.M, 'picks', pid)
    last = {}
    for f in sorted(os.listdir(d) if os.path.isdir(d) else []):
        if re.match(r'\d{4}-\d{2}-\d{2}.*\.txt$', f): last[f[:10]] = f
    out = []
    for week in sorted(last, reverse=True):
        names = []
        for line in open(os.path.join(d, last[week]), encoding='utf-8-sig'):
            n = cx.n(line.strip())
            if n and n not in names: names.append(n)
        out.append({'week': week, 'at': last[week][11:-4], 'names': names})
    return out

def add_author(cx, pid, pick, rows):
    """可勾選的頁面：開放發布 (pub)，並附上作者過去每週的清單 (只留這一頁還有的商品)"""
    live = {r[1] for r in rows}
    hist = [{'week': a['week'], 'names': [n for n in a['names'] if n in live]} for a in read_author_picks(cx, pid)]
    hist = [a for a in hist if a['names']]
    pick['pub'] = True
    if hist: pick['author'] = hist
    return pick

def read_conditions(cx):
    """每週條件 (例如這週爬塔有沒有獎勵層)：manual/conditions.csv 列出條件和受影響的入手方式，
    manual/picks/cond/ 記錄作者的設定，一行一個「條件=有」或「條件=沒有」。只認檔名排序最後的那個檔，沒有再發布就一直沿用；沒寫到的條件視為「有」。
    回傳 {'v': 檔名, 'list': [{'id', 'src', 'on'}, ...]}，網站依此決定要不要把那些入手方式列入每小時收益。"""
    src = {}
    for r in readcsv(os.path.join(cx.M, 'conditions.csv')):
        if len(r) >= 2 and r[0].strip() and r[1].strip(): src.setdefault(r[0].strip(), []).append(r[1].strip())
    d = os.path.join(cx.M, 'picks', 'cond')
    fs = sorted(f for f in (os.listdir(d) if os.path.isdir(d) else []) if re.match(r'\d{4}-\d{2}-\d{2}.*\.txt$', f))
    state = {}
    for line in (open(os.path.join(d, fs[-1]), encoding='utf-8-sig') if fs else []):
        k, eq, v = line.strip().partition('=')
        if eq: state[k.strip()] = v.strip() != '沒有'
    return {'v': fs[-1] if fs else '', 'list': [{'id': k, 'src': v, 'on': state.get(k, True)} for k, v in src.items()]}

def page_highlight(cx, snap_rows):
    """列出最新快照的全部商品，使用者自己勾選本週要講的商品；勾選結果存在瀏覽器，換頁、重新整理都還在。"""
    names, seen = [], set()
    for r in snap_rows:
        n = cx.n((r[1] or '').strip())
        if n and n not in seen:
            seen.add(n); names.append(n)
    rows = []
    for n in sorted(names):
        it = item_row(cx, '本週重點', n)
        rows.append(['本週重點', n] + it[2:8] + it[10:16])
    cols = [{'l': '來源', 'g': None, 'grp': None, 'hid': True}, {'l': '商品名', 'g': None, 'grp': None}]
    for gk, grp in (('週', '週(上週中位數)'), ('日', '日(最新一天)')):
        for l in BASE[:6]:
            cols.append({'l': l, 'g': gk, 'grp': grp})
    pick = add_author(cx, 'hl', {'keep': True, 'order': True, 'list': '本週清單', 'clear': '清空本週'}, rows)
    return {'id': 'hl', 'name': '本週重點', 'pick': pick,
            'blocks': [{'id': 'main', 'title': '本週重點', 'cols': cols, 'rows': rows, 'groupCol': None}]}

# ---------------- 新商品（資料最久不超過 N 天） ----------------
def page_newitems(cx, snap_rows, days=60, default=7):
    """第一筆資料距今不超過 days 天的商品全部放進頁面，並附上每件商品的天數 age；網站上的「天數」欄決定實際顯示幾天內的（預設 default 天）。"""
    st = cx.S; today = cx.today
    first = {}
    for n in st.names():
        a, b = st.val['sell0'][n], st.val['buy0'][n]
        for i in range(len(st.dates)):
            if (i < len(a) and a[i] is not None) or (i < len(b) and b[i] is not None):
                first[n] = st.dates[i]; break
    live = {cx.n((r[1] or '').strip()) for r in snap_rows}
    new = sorted((n for n, d in first.items() if (today - d).days <= days and n in live), key=lambda n: (-first[n].toordinal(), n))
    rows = []; age = {}
    for n in new:
        it = item_row(cx, '新商品', n)
        rows.append(['新商品', n] + it[2:8] + it[10:16]); age[n] = (today - first[n]).days
    cols = [{'l': '來源', 'g': None, 'grp': None, 'hid': True}, {'l': '商品名', 'g': None, 'grp': None}]
    for gk, grp in (('週', '週(上週中位數)'), ('日', '日(最新一天)')):
        for l in BASE[:6]:
            cols.append({'l': l, 'g': gk, 'grp': grp})
    return {'id': 'new', 'name': '新商品', 'blocks': [{'id': 'main', 'title': '新商品', 'cols': cols, 'rows': rows, 'groupCol': None, 'age': age, 'ageDefault': default}]}

# ---------------- 快照紀錄（每一次抓到的全部商品，不取中位數、不篩選） ----------------
def snapshot_files(cx, snaps):
    """回傳 (商品名清單, [(時間, 列)])。列 = [商品名編號, 買單數, 賣單數, 買0, 賣0, 買滿, 賣滿]；0 代表那個等級沒有掛單。"""
    names, idx, out = [], {}, []
    for s in snaps:
        rows = []
        for r in s['rows']:
            n = cx.n((r[1] or '').strip())
            if not n: continue
            if n not in idx: idx[n] = len(names); names.append(n)
            rows.append([idx[n], r[7], r[4], r[8], r[5], r[9], r[6]])
        out.append((s['time'], rows))
    return names, out

def page_snapshot(names, times):
    """網頁選到哪一次才載入 snaps/ 裡的那一份。raw：買賣單數只用在這一頁自己的篩選，不影響其他頁。"""
    cols = [{'l': '來源', 'hid': True}, {'l': '商品名'}] + [{'l': l} for l in BASE[:6]]
    return {'id': 'snap', 'name': '快照紀錄', 'blocks': [{'id': 'main', 'title': '快照紀錄', 'cols': cols, 'rows': [], 'groupCol': None, 'raw': True, 'snapNames': names, 'snapTimes': times}]}

# ---------------- Prime重生（入庫、出庫核桃 + Prime 戰甲／武器，可挑選，欄位同新商品） ----------------
def page_prime(cx, snap_rows):
    """入手方式含「入庫核桃」「出庫核桃」「Prime重生」的遺物，加上 Prime 戰甲／武器 (標籤有 prime，且有 warframe 或 weapon，排除 MOD)。
    沒有兌換物欄位，欄位與新商品相同；可挑選，勾選結果存在瀏覽器。"""
    live = {cx.n((r[1] or '').strip()) for r in snap_rows}
    relics, primes, seen = [], [], set()
    for r in readcsv(os.path.join(cx.M, 'source_class.csv')):
        n = cx.n(r[0].strip())
        if not n or n in seen or n not in live: continue
        tags, srcs = [t.strip() for t in r[1:7]], [x.strip() for x in r[7:]]
        if any(k in srcs for k in ('入庫核桃', '出庫核桃', 'Prime重生')): relics.append(n); seen.add(n)
        elif 'prime' in tags and ('warframe' in tags or 'weapon' in tags) and 'mod' not in tags: primes.append(n); seen.add(n)
    rows = []
    for n in relics + primes:
        it = item_row(cx, 'Prime重生', n)
        rows.append(['Prime重生', n] + it[2:8] + it[10:16])
    cols = [{'l': '來源', 'g': None, 'grp': None, 'hid': True}, {'l': '商品名', 'g': None, 'grp': None}]
    for gk, grp in (('週', '週(上週中位數)'), ('日', '日(最新一天)')):
        for l in BASE[:6]:
            cols.append({'l': l, 'g': gk, 'grp': grp})
    return {'id': 'prime', 'name': 'Prime重生', 'pick': add_author(cx, 'prime', {'keep': True, 'order': True, 'list': '本期清單', 'clear': '清空本期'}, rows),
            'blocks': [{'id': 'main', 'title': 'Prime重生', 'cols': cols, 'rows': rows, 'groupCol': None}]}

def page_arcane_like(cx, key, pid, name, ev_bug=False, exchange=True):
    """exchange=False：沒有「需兌換數」(例如儲藏箱，只有抽取機率與期望值)，不放需兌換數、價格/兌換數、排行。"""
    rows, raw_p = [], []
    for r in readcsv(os.path.join(cx.M, key + '.csv')):
        if not r[1].strip(): continue
        it = item_row(cx, r[0].strip(), cx.n(r[1].strip())); S, T, U = numf(r[2]), numf(r[3]), numf(r[4])
        E, G, M, O = it[4], it[6], it[12], it[14]
        V, W, X, Y = div(E, T), div(G, U), div(M, T), div(O, U)
        mulr = lambda a: (a * S) if isinstance(a, (int, float)) and isinstance(S, (int, float)) else None
        raw_p.append([mulr(V), mulr(W), mulr(X), mulr(Y)])
        if exchange: rows.append(it + [rn(S), T, U, rn(V), rn(W), rn(X), rn(Y)] + [rn(z) for z in raw_p[-1]])
        else: rows.append(it + [rn(S)] + [rn(z) for z in raw_p[-1]])
    cols = base_cols() + [col('抽取機率', None, '抽取')]
    if exchange:
        cols += [col('0等', None, '需兌換數'), col('滿等', None, '需兌換數'),
            col('0等', '週', '週 價格/兌換數'), col('滿等', '週', '週 價格/兌換數'), col('0等', '日', '日 價格/兌換數'), col('滿等', '日', '日 價格/兌換數')]
    cols += [col('0等', '週', '週 期望值p'), col('滿等', '週', '週 期望值p'), col('0等', '日', '日 期望值p'), col('滿等', '日', '日 期望值p')]
    main = {'id': 'main', 'title': '商品明細', 'cols': cols, 'rows': rows, 'groupCol': 0}
    ev = []
    for r in readcsv(os.path.join(cx.M, key + '_sources.csv')):
        s = r[0].strip()
        if not s: continue
        grp = [i for i, x in enumerate(rows) if x[0] == s]
        res = [s]
        for k in range(4):
            tot = sum(raw_p[i][k] for i in grp if isinstance(raw_p[i][k], (int, float)))
            if ev_bug: tot = tot / len(grp) if (k == 0 and grp) else tot       # 試算表只有第一欄除以筆數
            res.append(rn(tot))
        ev.append(res)
    evb = {'id': 'ev', 'title': '各來源期望值', 'cols': [{'l': h} for h in ['來源', '週 期望值(0等)', '週 期望值(滿等)', '日 期望值(0等)', '日 期望值(滿等)']], 'rows': ev, 'groupCol': None}
    lab = ['商品名', '價格/每兌換', '來源']
    rk = panes('rk', '週 價格/每兌換 排行', [(rank_desc(rows, 1, 21, 0), lab, '0等'), (rank_desc(rows, 1, 22, 0), lab, '滿等')])
    rkd = panes('rkd', '日 價格/每兌換 排行', [(rank_desc(rows, 1, 23, 0), lab, '0等'), (rank_desc(rows, 1, 24, 0), lab, '滿等')]) if exchange else None
    return {'id': pid, 'name': name, 'layout': 'tabs', 'blocks': [main, evb, rk, rkd] if exchange else [main, evb]}

def page_enemy(cx):
    """敵人掉落：enemies.csv 比儲藏箱多一欄「掉落敵人」(官方英文名)；enemies_sources.csv 決定歸一般或特殊敵人、要不要算期望值。"""
    p = page_arcane_like(cx, 'enemies', 'enemy', '敵人掉落', exchange=False)
    main, ev = p['blocks']
    src = readcsv(os.path.join(cx.M, 'enemies_sources.csv'))
    kind = {r[0].strip(): r[1].strip() for r in src}
    want = {r[0].strip() for r in src if r[2].strip()}
    who = [r[5].strip() for r in readcsv(os.path.join(cx.M, 'enemies.csv')) if r[1].strip()]
    at = len(base_cols())                       # 抽取機率 的位置；敵人掉落率常小於 0.1%，改用百分比才看得出差別
    cols = main['cols'][:at] + [col('掉落機率%', None, '掉落'), col('掉落敵人', None, '掉落')] + main['cols'][at + 1:]
    raw = [numf(r[2]) for r in readcsv(os.path.join(cx.M, 'enemies.csv')) if r[1].strip()]
    rows = [r[:at] + [rn(c * 100) if isinstance(c, (int, float)) else None, w or None] + r[at + 1:] for r, w, c in zip(main['rows'], who, raw)]
    blocks = [{'id': i, 'title': k, 'cols': cols, 'rows': [r for r in rows if kind.get(r[0]) == k], 'groupCol': 0, 'find': True}
              for i, k in (('main', '一般敵人'), ('sp', '特殊敵人'))]
    ev['rows'] = [r for r in ev['rows'] if r[0] in want]
    p['blocks'] = blocks + [ev]
    return p

# ---------------- 用官方商品資料核對手動表 (只列出不一致，不會自動改) ----------------
def check_official(cx, items, copies):
    """items: data/items.json；copies: 賦能 → 升滿要幾個。回傳待處理清單的段落。"""
    by = {v['zh']: v for v in items.values()}
    out, bad = [], []
    for r in readcsv(os.path.join(cx.M, 'source_class.csv')):
        v = by.get(cx.n(r[0].strip()))
        if not v or 'vaulted' not in v: continue
        src = {x.strip() for x in r[7:]}
        if v['vaulted'] and '出庫核桃' in src: bad.append(f'{r[0].strip()}：官方已入庫，表上是出庫核桃')
        if not v['vaulted'] and '入庫核桃' in src: bad.append(f'{r[0].strip()}：官方未入庫，表上是入庫核桃')
    if bad: out.append('【遺物入庫狀態與官方不同】 請確認 manual/source_class.csv\n' + '\n'.join('  ' + b for b in bad))
    bad = []
    for r in readcsv(os.path.join(cx.M, 'arcane_list.csv')):
        v = by.get(cx.n(r[0].strip()))
        if v and v.get('maxRank') is not None and num(r[1]) != v['maxRank']: bad.append(f"{r[0].strip()}：官方 {v['maxRank']}，表上 {r[1]}")
    if bad: out.append('【最高等級與官方不同】 請確認 manual/arcane_list.csv\n' + '\n'.join('  ' + b for b in bad))
    bad = []
    for fn in ('augment', 'enemies', 'exchange', 'rounds', 'vault'):
        rows = list(csv.reader(open(os.path.join(cx.M, fn + '.csv'), encoding='utf-8-sig')))
        i0, i1 = rows[0].index('需兌換數(0等)'), rows[0].index('需兌換數(滿等)')
        for r in rows[1:]:
            a, b = (num(r[i0]), num(r[i1])) if len(r) > i1 else (None, None)
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)): continue
            want = copies.get(cx.n(r[1].strip()), 1)
            if b != a * want: bad.append(f"{fn}.csv {r[0].strip()} / {r[1].strip()}：滿等應是 0等的 {want} 倍，表上 {r[i0]} → {r[i1]}")
    if bad: out.append('【賦能升滿份數不對】 請修正「需兌換數(滿等)」\n' + '\n'.join('  ' + b for b in bad))
    bad = []
    for r in readcsv(os.path.join(cx.M, 'ayatan_endo.csv')):
        v = by.get(cx.n(r[0].strip()))
        if not v or not v.get('baseEndo'): continue
        full = (v['baseEndo'] + 100 * v.get('maxAmberStars', 0) + 50 * v.get('maxCyanStars', 0)) * (1 + v.get('endoMultiplier', 0))
        got = max(x for x in map(num, r[1:]) if isinstance(x, (int, float)))
        if num(r[1]) != v['baseEndo'] or abs(got - full) > 1: bad.append(f"{r[0].strip()}：官方 {v['baseEndo']}～{rn(full)}，表上 {r[1]}～{rn(got)}")
    if bad: out.append('【塑像核心數與官方不同】 請確認 manual/ayatan_endo.csv\n' + '\n'.join('  ' + b for b in bad))
    return out

# ---------------- 豆卡 ----------------
def page_endo(cx, snap_rows):
    """snap_rows: 最新快照的 rows (順序=匯入分頁順序)。欄位 [slug,zh,en,tags,sell_n,min0_sell,minmax_sell,buy_n,max0_buy,maxmax_buy]"""
    hand = {}
    for r in readcsv(os.path.join(cx.M, 'arcane_list.csv')):
        if r[0].strip() and cx.n(r[0].strip()) not in hand: hand[cx.n(r[0].strip())] = (num(r[1]), r[2].strip())
    conv_rows = readcsv(os.path.join(cx.M, 'arcane_convert.csv'), header=False)
    # 特殊 MOD (安魂/防毒/效價)：稀有度都是 rare 但換算數字不同，名單上的商品「可兌換核心」先以這張表為準，
    # 沒列在這裡的才用稀有度對照。特殊 MOD 是消耗品(預設滿等、用一次減一級)，不用投入核心，所以不算投入量。
    special, special_rows = {}, []
    fp = os.path.join(cx.M, 'arcane_special.csv')
    if os.path.exists(fp):
        for r in readcsv(fp):
            if len(r) >= 3 and r[1].strip():
                nm_ = cx.n(r[1].strip())
                vals = [num(x) for x in r[2:] if x.strip() != '']
                if nm_ and vals:
                    special[nm_] = vals
                    special_rows.append([r[0].strip(), r[1].strip()] + vals)
                    hand.setdefault(nm_, (len(vals) - 1, 'rare'))
    # 阿耶檀識塑像：鑲不同星星可兌換的核心 (不用投入)。0等=不鑲星，滿等=全部鑲滿(表中最大值)
    ayatan, ayatan_rows, ayatan_head = {}, [], ['名稱']
    fa = os.path.join(cx.M, 'ayatan_endo.csv')
    if os.path.exists(fa):
        ar = readcsv(fa)
        ayatan_head = [h for h in readcsv(fa, header=False)[0]]
        for r in ar:
            if r and r[0].strip():
                nm_ = cx.n(r[0].strip())
                vals = [num(x) if x.strip() != '' else None for x in r[1:]]
                got = [v for v in vals if isinstance(v, (int, float))]
                if got:
                    ayatan[nm_] = (vals[0], max(got))
                    ayatan_rows.append([r[0].strip()] + vals)
                    hand.setdefault(nm_, (0, 'rare'))
    def table(r0, r1):
        t = {}
        for r in conv_rows[r0:r1]:
            if r[0].strip() and r[0].strip() not in t: t[r[0].strip()] = [num(x) for x in r[1:12]]
        return t
    CORE, COST = table(1, 11), table(13, 23)
    def lk(t, rar, k):
        v = t.get(rar); 
        if v is None or k >= len(v): return None
        return v[k] if v[k] != '' else None
    items = []
    seen = set()
    for r in snap_rows:
        n = r[1]
        if n in hand and n not in seen:
            seen.add(n)
            mx, rar = hand[n]
            wk = cx.weekly(n)          # [buy_n, sell_n, buy0, sell0, buymax, sellmax,...]
            d = [rn(r[4]), rn(r[5]), rn(r[6]), rn(r[7]), rn(r[8]), rn(r[9])]   # sell_n,sell0,sellmax,buy_n,buy0,buymax
            S = lk(CORE, rar, 0); T = lk(CORE, rar, (mx if isinstance(mx, (int, float)) else 0))
            if n in special:
                sp_ = special[n]; S = sp_[0]; T = sp_[min(int(mx) if isinstance(mx, (int, float)) else 0, len(sp_) - 1)]
            if n in ayatan: S, T = ayatan[n]
            U = lk(COST, rar, 0); V = lk(COST, rar, (mx if isinstance(mx, (int, float)) else 0))
            if n in special or n in ayatan: V = None      # 特殊 MOD 是消耗品、預設就是滿等，不用投入核心 → 不算投入量
            mu = max(U if isinstance(U, (int, float)) else 0, 1)
            H, I, K, L = wk[3], wk[4], wk[2], wk[5]
            N, O, Q, R = d[1], d[2], d[4], d[5]
            # 買家：花白金跟別人買滿級(或0等)的卡再分解 → 按「最低賣價」買 → 每白金換到的核心 = 可兌換核心 / 最低賣價
            # 賣家：先投入核心把 MOD 升級 → 賣給出價最高的買單 → 每白金要投入的核心 = 需投入核心 / 最高買價
            vals = dict(W=div(mu, K), X=div(S, H), Y=div(V, I), Z=div(T, L), AA=div(mu, Q), AB=div(S, N), AC=div(V, R), AD=div(T, O))
            if n in special or n in ayatan: vals['W'] = vals['AA'] = None      # 沒有投入，投入相關的數字都不算
            items.append((n, mx, vals))
    def srt(key, only10=False):
        rows = [[n, v[key]] for n, mx, v in items if (not only10 or (mx == 10 and v[key] is not None))]
        # 投入豆子/白金(賣家)：數字越小越划算 → 由小到大；換豆子/白金(買家)：越大越划算 → 由大到小
        inv = key in ('W', 'Y', 'AA', 'AC')
        withv = sorted([x for x in rows if x[1] is not None and not (inv and x[1] == 0)], key=(lambda x: x[1]) if inv else (lambda x: -x[1]))
        out = withv      # 沒有數字的列不放進網站資料
        return [[a, rn(b)] for a, b in out]
    nm = ['名稱', '核心/白金']
    def two(id_, title, a, b, la, lb):
        ps = []
        if a: ps.append({'id': f'{id_}_0', 'title': f'{title} · {la}', 'cols': [{'l': l} for l in nm], 'rows': srt(a), 'groupCol': None, 'key': [1]})
        if b: ps.append({'id': f'{id_}_1', 'title': f'{title} · {lb}', 'cols': [{'l': l} for l in nm], 'rows': srt(b), 'groupCol': None, 'key': [1]})
        return {'id': id_, 'title': title, 'panes': ps}      # 賣家 0 等不用投入核心，沒有意義 → 只放滿等 (a=None)
    def ten(id_, title, specs):
        return {'id': id_, 'title': title, 'panes': [{'id': f'{id_}_{i}', 'title': f'{title} · {sub}', 'cols': [{'l': l} for l in labs], 'rows': srt(k, True), 'groupCol': None, 'key': [1]} for i, (k, labs, sub) in enumerate(specs)]}
    head = [str(x) if x is not None else '' for x in [num(x) if num(x) is not None else '' for x in conv_rows[0][:12]]]
    head = [h for h in conv_rows[0][:12]]
    crow = [[num(x) if x.strip() != '' else None for x in r[:12]] for r in conv_rows if r and r[0].strip()]
    conv = {'id': 'conv', 'title': '核心換算表(可兌換/需投入)', 'cols': [{'l': h} for h in head], 'rows': crow[1:], 'groupCol': None}
    conv2 = {'id': 'conv2', 'title': '特殊MOD換算表(安魂/防毒/效價)', 'cols': [{'l': h} for h in ['類型', '名稱', '0', '1', '2', '3']], 'rows': [r + [None] * (6 - len(r)) for r in special_rows], 'groupCol': None}
    conv3 = {'id': 'conv3', 'title': '阿耶檀識塑像換算表', 'cols': [{'l': h} for h in ayatan_head], 'rows': ayatan_rows, 'groupCol': None}
    b = [two('db', '每日 平均核心/白金 · 買', 'AB', 'AD', '0等最低價', '滿等最低價'),
         two('ds', '每日 平均核心/白金 · 賣', None, 'AC', '0等最高價', '滿等最高價'),
         two('wb', '每週 平均核心/白金 · 買', 'X', 'Z', '0等最低價', '滿等最低價'),
         two('ws', '每週 平均核心/白金 · 賣', None, 'Y', '0等最高價', '滿等最高價'),
         ten('vd', '每日(僅十等)', [('AD', ['名稱', '每白金換豆子'], '最低賣價(滿等)'), ('AC', ['名稱', '每白金投入豆子'], '最高買價(滿等)')]),
         ten('vw', '每週(僅十等)', [('Z', ['名稱', '每白金換豆子'], '最低賣價(滿等)'), ('Y', ['名稱', '每白金投入豆子'], '最高買價(滿等)')]),
         conv, conv2, conv3]
    return {'id': 'endo', 'name': '豆卡表', 'layout': 'tabs', 'blocks': b}

# ---------------- 概覽 (由其他頁的結果組成) ----------------
def _blocks(page):
    o = {}
    for b in page['blocks']:
        for p in (b['panes'] if 'panes' in b else [b]): o[p['id']] = p
    return o

def page_overview(P):
    """P: {page id: page}。概覽頁是把各分頁的重點表並排放在一起。"""
    def zipcols(blks, labels, grps):
        n = max(len(b['rows']) for b in blks)
        rows = []
        for i in range(n):
            row = []
            for b in blks:
                row += (b['rows'][i] if i < len(b['rows']) else [None] * len(b['cols']))
            rows.append(row)
        return rows
    def mk(id_, title, labels, grps, rows, srcs=None):
        """srcs = [(頁面id, 窗格id, 欄數), ...]：每一欄記下它來自哪個窗格的第幾欄，網站用來沿用原頁的小數位數與隱藏項目"""
        cols = [{'l': l, 'grp': g} for l, g in zip(labels, grps)]
        k = 0
        for pid, bid, n in (srcs or []):
            for j in range(n):
                cols[k]['src'] = [pid, bid, j]; k += 1
        d = {'id': id_, 'title': title, 'cols': cols, 'rows': rows, 'groupCol': None}
        if srcs and len(srcs) == 1: d['src'] = [srcs[0][0], srcs[0][1]]
        return d
    R, E, PL, EX, AR = (_blocks(P[k]) for k in ('rep', 'endo', 'plain', 'exch', 'arc'))
    two = lambda b: dict(b, cols=b['cols'][:2], rows=[r[:2] for r in b['rows']])      # 概覽只要 商品名+價格，不帶「來源」欄
    PL = {k: two(v) for k, v in PL.items()}; EX = {k: (two(v) if k.startswith('w2') else v) for k, v in EX.items()}
    out = [mk('rep0', '週 聲望 · 0等', ['入手方式', '每白金/聲望', '名稱'], [None] * 3, [r[:3] for r in R['s0']['rows']], [('rep', 's0', 3)]),
           mk('rep1', '週 聲望 · 滿等', ['入手方式', '每白金/聲望', '名稱'], [None] * 3, [r[:3] for r in R['s1']['rows']], [('rep', 's1', 3)])]
    for _d, _k in zip(out, ('s0', 's1')):
        if R[_k].get('cand'): _d['cand'] = R[_k]['cand']
    out.append(mk('plain', '週 平原資源相關', ['商品名', '價格', '商品名', '價格'], ['最高買單價格(0等)'] * 2 + ['最高買單價格(滿等)'] * 2, zipcols([PL['pr_0'], PL['pr_1']], None, None), [('plain', 'pr_0', 2), ('plain', 'pr_1', 2)]))
    ev = [E['vd_0'], E['vd_1'], E['vw_0'], E['vw_1']]
    out.append(mk('endo', '豆卡表', ['滿等', '每白金換多少豆子', '滿等', '每白金投入多少豆子', '滿等', '每白金換多少豆子', '滿等', '每白金投入多少豆子'],
                  ['每日(僅十等) 最低賣價'] * 2 + ['每日(僅十等) 最高買價'] * 2 + ['每週(僅十等) 最低賣價'] * 2 + ['每週(僅十等) 最高買價'] * 2, zipcols(ev, None, None), [('endo', 'vd_0', 2), ('endo', 'vd_1', 2), ('endo', 'vw_0', 2), ('endo', 'vw_1', 2)]))
    out.append(mk('exch', '週 兌換', ['商品名', '價格/每小時', '商品名', '價格/每小時'], ['最高買單價格(0等)'] * 2 + ['最高買單價格(滿等)'] * 2, zipcols([EX['w2_0'], EX['w2_1']], None, None), [('exch', 'w2_0', 2), ('exch', 'w2_1', 2)]))
    out.append(mk('arc', '賦能組合包', ['各自期望值', '最高買單價格(0等)', '最高買單價格(滿等)', '最高買單價格(0等)', '最高買單價格(滿等)'],
                  [None, '期望值 週 價格/兌換數', '期望值 週 價格/兌換數', '期望值 日 價格/兌換數', '期望值 日 價格/兌換數'], AR['ev']['rows'], [('arc', 'ev', 5)]))
    return {'id': 'video', 'name': '概覽', 'layout': 'row', 'blocks': out}

# ---------------- 入手方式分類篩選 ----------------
def page_source(cx):
    cnt, order = {}, []
    for n, srcs in cx.sources.items():
        for s in srcs:
            if s:
                if s not in cnt: order.append(s)
                cnt[s] = cnt.get(s, 0) + 1
    tags = [[s, cnt[s]] for s in sorted(order, key=lambda s: -cnt[s])]
    rows = []
    for n, srcs in cx.sources.items():
        if not any(srcs): continue
        w, d = cx.weekly(n), cx.daily(n)
        rows.append([' / '.join(s for s in srcs if s), n, ' · '.join(t for t in cx.tags[n] if t) or None] + w[:6] + d[:6])
    b = [{'id': 'tags', 'title': '入手方式一覽 (商品數)', 'cols': [{'l': '入手方式'}, {'l': '商品數'}], 'rows': tags, 'groupCol': None},
         {'id': 'filt', 'title': '全部商品的入手方式', 'cols': [col(h) for h in ('入手方式', '商品名', '標籤')] + [col(h, g, grp) for g, grp in (('週', '週(上週中位數)'), ('日', '日(最新一天)')) for h in BASE[:6]],
          'rows': rows, 'groupCol': 0,
          # multi：第 0 欄是以「 / 」相連的多個入手方式，不分主次；網頁改用打字搜尋挑選、可自選隱藏欄位，並把商品名排在最前面
          'multi': ' / ', 'ord': [1, 0] + list(range(2, 15))}]
    return {'id': 'src', 'name': '入手方式分類篩選', 'layout': 'tabs', 'blocks': b}
