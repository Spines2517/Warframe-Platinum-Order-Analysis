"""紫卡的兩個分頁：把 data/riven/ 整理成網站要用的格式。週數、顯示幾項詞條由網頁自己算 (index.html 的 rvTrend / rvAttr)。"""
import datetime as dt
import json
import os

MIN_SHARE = 0.1     # 開價低於成交中位數一成的是佔位價 (例如掛 1 白金等人出價)，不當成最低賣價


def _monday(week):
    y, w = week.split('_W')
    return dt.date.fromisocalendar(int(y), int(w), 1)


def load(root):
    d = os.path.join(root, 'data', 'riven')
    try:
        return [json.load(open(os.path.join(d, f), encoding='utf-8')) for f in ('names.json', 'weekly.json', 'listings.json')]
    except FileNotFoundError:
        return None


def build(root):
    """回傳 (分頁清單, 給網頁的資料, {繁: (簡, 英)})；還沒抓過紫卡資料時分頁清單是空的。"""
    got = load(root)
    if not got: return [], None, {}
    names, weekly, listings = got
    f = os.path.join(root, 'data', 'riven', 'run.json')
    run = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    lang, label = {}, {}
    for slug, (t, s, e) in names['weapons'].items():      # 官方中文名 + 英文名，玩家兩種都在用
        label[slug] = t if t == e else f'{t} ({e})'
        lang[label[slug]] = (s if s == e else f'{s} ({e})', e)
    for t, s, e in names['attrs'].values(): lang[t] = (s, e)
    # 週：中間缺的週也佔一格 (空資料)，「N 週前」才會對到正確的那一週
    weeks, d = [], _monday(min(weekly))
    while d <= _monday(max(weekly)):
        weeks.append('{}_W{:02d}'.format(*d.isocalendar()[:2])); d += dt.timedelta(weeks=1)
    slug_of = {v[2].lower(): k for k, v in names['weapons'].items()}
    hist = {}
    for i, w in enumerate(weeks):
        for en, (u, r, pop) in weekly.get(w, {}).items():
            if en not in slug_of: continue
            h = hist.setdefault(slug_of[en], [[None] * len(weeks) for _ in range(3)])
            h[0][i], h[1][i], h[2][i] = u, r, pop
    attrs = sorted(names['attrs']); ai = {a: i for i, a in enumerate(attrs)}

    def low(slug, k):
        med = next((v for v in reversed(hist[slug][k]) if v), 0) if slug in hist else 0
        return next((p for p in listings.get(slug, {}).get('low', [[], []])[k] if p >= med * MIN_SHARE), None)
    trend = [[label[s], *h, low(s, 0), low(s, 1), listings.get(s, {}).get('n'), listings.get(s, {}).get('t')] for s, h in hist.items()]
    share = [[label[s], v['n'], v['t']] + [[[ai[a], n] for a, n in sorted(v[k].items(), key=lambda x: -x[1]) if a in ai] for k in ('pos', 'neg')]
             for s, v in listings.items() if v['n']]
    share.sort(key=lambda r: -r[1])
    data = {'weeks': [_monday(w).isoformat() for w in weeks], 'trend': trend, 'attrs': [names['attrs'][a][0] for a in attrs], 'share': share,
            'run': run and [run['start'], run['end']]}
    blk = lambda i, t: {'id': i, 'title': t, 'rv': i, 'cols': [], 'rows': [], 'groupCol': None}
    pages = [{'id': 'riven', 'name': '紫卡行情', 'layout': 'tabs', 'blocks': [blk('hot', '熱門武器'), blk('up', '已洗漲價'), blk('dn', '已洗跌價'), blk('rise', '熱度上升')]},
             {'id': 'rvattr', 'name': '紫卡詞條', 'blocks': [blk('attr', '各武器詞條占比')]}]
    return (pages if len(share) else pages[:1]), data, lang
