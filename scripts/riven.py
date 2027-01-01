"""紫卡行情 (官方每週成交) 與紫卡詞條 (每週統計一次掛單) 兩頁：把 data/riven/ 整理成網站要用的格式。
比較幾週、顯示幾項詞條由網頁自己算 (index.html 的 rvTrend / rvAttr)。"""
import datetime as dt
import json
import os


# 武器類型的名稱取自對照表的「○○裂罅 MOD （尚未揭開）」。鍵是市場或官方檔案寫的類型
TYPES = [('rifle', '步槍', '步枪', 'Rifle'), ('shotgun', '霰彈槍', '霰弹枪', 'Shotgun'), ('pistol', '手槍', '手枪', 'Pistol'), ('melee', '近戰', '近战', 'Melee'),
         ('kitgun', '組合槍', '组合枪', 'Kitgun'), ('zaw', 'Zaw', 'Zaw', 'Zaw'), ('archgun', 'ARCHWING 槍械', '曲翼枪械', 'Archgun'), ('companion', '夥伴武器', '同伴武器', 'Companion Weapon')]


def _types(root, names, label):
    """{武器: 類型}、用到的類型 (照固定順序)、不認得的類型；沒有資料時網頁不顯示類型選單"""
    try: raw = json.load(open(os.path.join(root, 'data', 'riven', 'types.json'), encoding='utf-8'))
    except FileNotFoundError: return {}, [], []
    # 以官方成交檔為準 (例如 Bronco 是手槍紫卡)；夥伴武器官方寫成步槍、近戰等，改看市場的分組，才對得上「夥伴武器裂罅」
    raw = {s: 'sentinel' if v[1] == 'sentinel' else next((x for x in v if x), '') for s, v in raw.items()}
    tr = {k: t for k, t, _, _ in TYPES} | {'companion weapon': '夥伴武器', 'sentinel': '夥伴武器'}
    got = {label[n[2].lower()]: tr[raw[s]] for s, n in names.items() if raw.get(s) in tr}
    return got, [t for _, t, _, _ in TYPES if t in got.values()], sorted({v for v in raw.values() if v not in tr} | {'(沒有類型) ' + n[0] for s, n in names.items() if s not in raw})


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
    data = {'weeks': [_monday(w).isoformat() for w in weeks], 'trend': [[label[en], *h] for en, h in hist.items()],
            'slug': {label[n[2].lower()]: s for s, n in names.items()}}      # 武器連到市場的紫卡搜尋頁用
    typ, used, _ = _types(root, names, label)
    if used:
        data.update(type=typ, types=used)
        tr = {k: t for k, t, _, _ in TYPES} | {'companion weapon': '夥伴武器'}      # 未開紫卡的成交價，官方檔案另外列
        try: veil = json.load(open(os.path.join(root, 'data', 'riven', 'veiled.json'), encoding='utf-8'))
        except FileNotFoundError: veil = {}
        data['veil'] = {t: [next((v[0] for k, v in veil.get(w, {}).items() if tr.get(k) == t), None) for w in weeks] for t in used}
        lang.update({t: (s, e) for _, t, s, e in TYPES if t in used})
    blk = lambda i, t: {'id': i, 'title': t, 'rv': i, 'cols': [], 'rows': [], 'groupCol': None}
    pages = [{'id': 'riven', 'name': '紫卡行情', 'layout': 'tabs', 'blocks': [blk('hot', '熱門武器'), blk('up', '已洗漲價'), blk('dn', '已洗跌價'), blk('rise', '熱度上升')] + ([blk('cat', '各類開出價')] if used else [])}]
    try:
        attrs, stats = [json.load(open(os.path.join(root, 'data', 'riven', f), encoding='utf-8')) for f in ('attrs.json', 'stats.json')]
    except FileNotFoundError:
        return pages, data, lang
    for t, s, e in attrs.values(): lang.setdefault(t, (s, e))
    ids = sorted(attrs); ai = {a: i for i, a in enumerate(ids)}
    # 抓取時間是 UTC，網頁顯示台灣日期
    day = lambda t: (dt.datetime.fromisoformat(t) + dt.timedelta(hours=8)).date().isoformat()
    share = [[label[names[s][2].lower()], v['n'], day(v['t'])] + [[[ai[a], n] for a, n in sorted(v[k].items(), key=lambda x: -x[1]) if a in ai] for k in ('pos', 'neg')]
             for s, v in stats.items() if s in names and v['n'] and v['t']]
    if share:
        share.sort(key=lambda r: -r[1])
        data.update(attrs=[attrs[a][0] for a in ids], aid=ids, share=share, total=len(names), got=sum(1 for s, v in stats.items() if s in names and v['t']))
        pages.append({'id': 'rvattr', 'name': '紫卡詞條', 'blocks': [blk('attr', '各武器詞條占比')]})
    return pages, data, lang


def todo(root, today):
    """待處理清單：超過 9 天沒更新 (每週應該更新一次) 或抓取有問題的武器"""
    try:
        names, stats, attrs = [json.load(open(os.path.join(root, 'data', 'riven', f), encoding='utf-8')) for f in ('names.json', 'stats.json', 'attrs.json')]
    except FileNotFoundError:
        return []
    old = (today - dt.timedelta(days=9)).isoformat()
    first = not all(s in stats for s in names) and min(v['t'] or '9' for v in stats.values()) >= old      # 第一輪還沒抓完不算問題
    bad = [f"  {n[0]} ({n[2]})：{stats.get(s, {}).get('bad') or '超過 9 天沒更新'}" for s, n in names.items()
           if s in stats and (stats[s]['t'] < old or stats[s].get('bad')) or s not in stats and not first]
    lab = {n[2].lower(): n[0] for n in names.values()}
    miss = _types(root, names, lab)[2]
    unk = sorted({a for v in stats.values() for k in ('pos', 'neg') for a in v[k]} - set(attrs))
    out = [f'【紫卡詞條：{len(bad)} 把武器的資料沒抓好】 通常隔天會自動補抓；連續幾天都在才需要處理\n' + '\n'.join(bad[:30])] if bad else []
    if miss: out.append('【紫卡武器類型：認不得或缺少的類型】 用類型篩選時找不到這些武器\n' + '\n'.join('  ' + a for a in miss[:30]))
    if unk: out.append('【紫卡詞條：官方詞條清單裡找不到的詞條】 沒有列在網頁上\n' + '\n'.join('  ' + a for a in unk))
    return out
