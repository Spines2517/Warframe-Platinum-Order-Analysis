"""大更新後使用：列出市場網站上有、但 manual/source_class.csv 還沒分類的商品，以及公告名單裡找不到的名稱。
用法：
  python scripts/check_new_items.py                     # 需要能連 api.warframe.market
  python scripts/check_new_items.py 公告名單.txt         # 另外檢查名單 (一行一個英文名)
  python scripts/check_new_items.py --csv 新商品.csv     # 另外輸出 source_class.csv 格式的草稿列
--csv 的草稿只填「商品名」(API 繁體名稱) 與「標籤1~6」(API 的 tags)，入手方式全部留空，
要由作者確認後再填，貼進 manual/source_class.csv。草稿檔不會自動合併，也不要提交它。
"""
import csv, json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = os.path.join(ROOT, 'manual', 'source_class.csv')

argv = sys.argv[1:]
csv_out = None
if '--csv' in argv:
    i = argv.index('--csv')
    if i + 1 >= len(argv): sys.exit('--csv 後面要接輸出檔名')
    csv_out = argv[i + 1]; del argv[i:i + 2]

def get(lang):
    req = urllib.request.Request('https://api.warframe.market/v2/items', headers={'Language': lang, 'User-Agent': 'WFM-Searcher-check/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)'})
    return json.load(urllib.request.urlopen(req, timeout=60))['data']

en, zh = get('en'), get('zh-hant')
zmap = {x['slug']: (x['i18n'].get('zh-hant') or {}).get('name') for x in zh}
have = {r[0] for r in csv.reader(open(SC, encoding='utf-8-sig'))}
al = {r[0]: r[1] for r in list(csv.reader(open(os.path.join(ROOT, 'manual', 'name_aliases.csv'), encoding='utf-8-sig')))[1:] if len(r) > 1}
have |= {al[n] for n in al if n in have}  # 舊名稱已分類時，視為新名稱已分類
miss = [(x['slug'], zmap.get(x['slug']), x['i18n']['en']['name'], '/'.join(x.get('tags', []))) for x in en if zmap.get(x['slug']) not in have]
print(f'API 商品 {len(en)} 個，尚未分類 {len(miss)} 個')
for m in miss: print('  ', *m, sep=' | ')
if argv:
    names = {x['i18n']['en']['name'].lower() for x in en}
    bad = [l.strip() for l in open(argv[0], encoding='utf-8') if l.strip() and l.strip().lower() not in names]
    print('名單中市場網站找不到的：', bad or '無')
if csv_out:
    header = next(csv.reader(open(SC, encoding='utf-8-sig')))
    n_tag = sum(1 for h in header if h.startswith('標籤'))
    with open(csv_out, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        for slug, zh_name, en_name, tags in miss:
            if not zh_name: continue
            t = tags.split('/') if tags else []
            if len(t) > n_tag: print(f'⚠️ {zh_name} 的 tags 超過 {n_tag} 個，只保留前 {n_tag} 個：{tags}')
            w.writerow([zh_name] + (t + [''] * n_tag)[:n_tag] + [''] * (len(header) - 1 - n_tag))
    print(f'草稿已寫到 {csv_out}：入手方式全部留空，確認後再貼進 manual/source_class.csv')
