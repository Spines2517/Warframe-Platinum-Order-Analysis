"""WFM 核心：讀取歷史(舊 CSV + 爬蟲快照)，算出「每週中位數」與「最新值」。
這是試算表「每週中位數及熱門商品計算」分頁的 Python 版本。"""
import collections, csv, glob, gzip, json, os, re, statistics, datetime as dt

DATE = re.compile(r'(\d{4})-(\d{2})-(\d{2})')
M = ['sell_n', 'sell0', 'sellmax', 'buy_n', 'buy0', 'buymax']   # 與快照 fields 順序一致

def wmedian(pairs):
    """加權中位數：[(值, 權重)]；權重剛好對半時取中間兩個值的平均"""
    pairs = sorted(pairs); half = sum(w for _, w in pairs) / 2; c = 0
    for k, (v, w) in enumerate(pairs):
        c += w
        if abs(c - half) < 1e-9 and k + 1 < len(pairs): return (v + pairs[k + 1][0]) / 2
        if c > half: return v
    return None

def _num(t):
    t = (t or '').strip().replace(',', '')
    if t == '': return None
    try: return float(t)
    except ValueError: return None

def read_legacy(paths):
    """paths: dict metric -> csv。各檔欄數可能不同，依時間戳對齊。回傳 (stamps, {metric: {name: [values per stamp]}})。"""
    raw = {}
    for m, p in paths.items():
        op = gzip.open if p.endswith('.gz') else open
        rows = list(csv.reader(op(p, 'rt', encoding='utf-8-sig', newline='')))
        hdr = [c.strip() for c in rows[0]]
        cols = [(j, h) for j, h in enumerate(hdr) if j > 0 and DATE.search(h)]
        raw[m] = (cols, rows[1:])
    stamps = sorted({h for cols, _ in raw.values() for _, h in cols})
    pos = {h: i for i, h in enumerate(stamps)}
    data = {}
    for m, (cols, rows) in raw.items():
        d = {}
        for r in rows:
            if not r or not r[0].strip(): continue
            arr = [None] * len(stamps)
            for j, h in cols:
                if j < len(r): arr[pos[h]] = _num(r[j])
            d[r[0].strip()] = arr
        data[m] = d
    return stamps, data

def read_snapshots(folder):
    out = []
    for f in sorted(glob.glob(os.path.join(folder, '*.json.gz'))):
        s = json.load(gzip.open(f, 'rt', encoding='utf-8'))
        out.append(s)
    return out

class Store:
    """runs: [(stamp, date)]；val[metric][name] = [每個 run 的值或 None]"""
    def __init__(self, legacy=None, snaps=None, alias=None):
        self.stamps, self.val = [], {m: {} for m in M}
        alias = alias or {}
        if legacy:
            st, d = legacy
            self.stamps = list(st)
            for m in M:
                for n, v in d.get(m, {}).items():
                    n = alias.get(n, n); self.val[m].setdefault(n, [None] * len(st))
                    self.val[m][n] = v
        for s in snaps or []:
            t = s['time']
            if t in self.stamps: continue
            k = len(self.stamps); self.stamps.append(t)
            for m in M:
                for n in self.val[m]: self.val[m][n].append(0.0)   # 沒掛單 = 0 (與舊試算表一致)
            seen = set()
            for r in s['rows']:
                name = r[1]; seen.add(name)
                for m, x in zip(M, r[4:10]):
                    arr = self.val[m].get(name)
                    if arr is None:
                        arr = self.val[m][name] = [None] * k + [0.0]
                    arr[k] = float(x) if x is not None else 0.0
            # 其他 metric 對新商品補齊長度
            for m in M:
                for n, arr in self.val[m].items():
                    if len(arr) < k + 1: arr.extend([None] * (k + 1 - len(arr)))
        self.dates = [dt.date(*map(int, DATE.search(x).groups())) for x in self.stamps]

    def names(self): return list(self.val['sell0'].keys())

    def idx_window(self, today, days=7):
        return [i for i, d in enumerate(self.dates) if (today - d).days <= days and d <= today]

    def series(self, name, kind):
        v = self.val
        g = lambda m: v[m].get(name) or [None] * len(self.stamps)
        if kind in M: return g(kind)
        if kind in ('spread0', 'spreadmax'):
            s, b = g('sell0'), g('buy0' if kind == 'spread0' else 'buymax')
            if kind == 'spreadmax': s = g('sellmax')
            return [(x - y) if (x is not None and y is not None and x > 0 and y > 0) else (0.0 if x is not None and y is not None else None) for x, y in zip(s, b)]
        raise KeyError(kind)

    def weekly(self, name, kind, today):
        """週中位數。掛單總數 = 近 7 天「每天的中位數」再取中位數。
        價格與價差 = 加權中位數：越近期越重，每往前 3 天權重減半；同一天不論跑幾輪，合計只算一天的份量。
        2027-01-01 用 12 月的 57 份快照比較過 11 種算法 (用過去 7 天猜之後 1～7 天的價格)，這個在前後兩段時間都比不加權的準，平均誤差少約 5%。
        價格與價差：0 代表那次沒人掛單，不是 0 白金。大多數時間有人掛單的商品，只取有掛單的那幾次，價格才不會被 0 拉低；
        大多數時間沒人掛單的照舊顯示 0，不進排行 (偶爾一張掛單不能代表行情)。掛單總數一律把 0 算進去。"""
        ix = self.idx_window(today); s = self.series(name, kind)
        def med():
            by_day = {}
            for i in ix:
                if s[i] is not None: by_day.setdefault(self.dates[i], []).append(s[i])
            xs = [statistics.median(v) for v in by_day.values()]
            return statistics.median(xs) if xs else None
        m = med()
        if not m or kind in ('sell_n', 'buy_n'): return m
        xs = [(s[i], self.dates[i]) for i in ix if s[i]]
        per = collections.Counter(d for _, d in xs)
        return wmedian([(v, .5 ** ((today - d).days / 3) / per[d]) for v, d in xs])

    def latest(self, name, kind):
        s = self.series(name, kind)
        return s[-1] if s else None
