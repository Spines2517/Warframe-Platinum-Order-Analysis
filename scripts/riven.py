"""紫卡行情頁：把 data/riven/ (官方每週成交) 整理成網站要用的格式。比較幾週由網頁自己算 (index.html 的 rvTrend)。"""
import datetime as dt
import json
import os


def _monday(week):
    y, w = week.split('_W')
    return dt.date.fromisocalendar(int(y), int(w), 1)


def build(root):
    """回傳 (分頁清單, 給網頁的資料, {繁: (簡, 英)})；還沒抓過紫卡資料時分頁清單是空的。"""
    try:
        names, weekly = [json.load(open(os.path.join(root, 'data', 'riven', f), encoding='utf-8')) for f in ('names.json', 'weekly.json')]
    except FileNotFoundError:
        return [], None, {}
    lang, label = {}, {}
    for t, s, e in names.values():      # 官方中文名 + 英文名，玩家兩種都在用
        label[e.lower()] = k = t if t == e else f'{t} ({e})'
        lang[k] = (s if s == e else f'{s} ({e})', e)
    # 週：中間缺的週也佔一格 (空資料)，「N 週前」才會對到正確的那一週
    weeks, d = [], _monday(min(weekly))
    while d <= _monday(max(weekly)):
        weeks.append('{}_W{:02d}'.format(*d.isocalendar()[:2])); d += dt.timedelta(weeks=1)
    hist = {}
    for i, w in enumerate(weeks):
        for en, v in weekly.get(w, {}).items():
            if en not in label: continue
            h = hist.setdefault(en, [[None] * len(weeks) for _ in range(3)])
            for k in range(3): h[k][i] = v[k]
    data = {'weeks': [_monday(w).isoformat() for w in weeks], 'trend': [[label[en], *h] for en, h in hist.items()]}
    blk = lambda i, t: {'id': i, 'title': t, 'rv': i, 'cols': [], 'rows': [], 'groupCol': None}
    return [{'id': 'riven', 'name': '紫卡行情', 'layout': 'tabs', 'blocks': [blk('hot', '熱門武器'), blk('up', '已洗漲價'), blk('dn', '已洗跌價'), blk('rise', '熱度上升')]}], data, lang
