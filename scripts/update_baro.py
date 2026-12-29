#!/usr/bin/env python3
"""從 Warframe WIKI 抓「虛空商人上次帶來的日期」，寫成 manual/baro_last.csv (只留每樣商品最近一次)。
用法 (在 repo 根目錄): python3 scripts/update_baro.py [已下載的模組檔]
什麼時候要跑：nightwave_baro.csv 加了新的虛空商人商品，或有一段時間沒有發布虛空商人清單。平常不用跑，網站會用作者發布的清單接著更新日期。
TennoCon 會場的特別販售不算。資料來源：https://wiki.warframe.com/w/Module:Baro/data (CC BY-SA)"""
import csv, os, re, sys, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = os.path.join(ROOT, 'manual')
URL = 'https://wiki.warframe.com/index.php?' + urllib.parse.urlencode({'title': 'Module:Baro/data', 'action': 'raw'})
ALWAYS = '每次都有'
# 英文名和 WIKI 寫法不同的商品 → WIKI 的名稱 (棱晶 雷射點發是買棱晶 陰影附贈的)
SAME = {'Sands Of Inaros': 'Sands of Inaros Blueprint', 'Baro Void-Signal (Key)': 'Baro Void-Signal',
        'Prisma Shade Set': 'Prisma Shade', 'Prisma Burst Laser': 'Prisma Shade'}

def parse(text):
    """Lua 表 → {小寫英文名: 最近一次日期 或 ALWAYS}。只看電腦版與全平台共用的日期"""
    out, name, key = {}, None, None
    for ln in text.splitlines():
        m = re.match(r'^\t\t\["(.+)"\] = \{', ln)
        if m: name, key = m[1].lower(), None; continue
        if name is None: continue
        m = re.match(r'^\t\t\t(\w+) = (.*)$', ln)
        if m: key = m[1]
        if key == 'IsAlways' and 'true' in ln: out[name] = ALWAYS
        if key in ('OfferingDates', 'PcOfferingDates') and out.get(name) != ALWAYS:
            for d in re.findall(r'"(\d{4}-\d\d-\d\d)"', ln): out[name] = max(out.get(name, ''), d)
    return out

def rows(f): return list(csv.reader(open(os.path.join(M, f), encoding='utf-8-sig')))[1:]

if __name__ == '__main__':
    if len(sys.argv) > 1: text = open(sys.argv[1], encoding='utf-8').read()
    else: text = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'baro-last-seen/1.0 (python script)'}), timeout=60).read().decode('utf-8')
    wiki = parse(text)
    if len(wiki) < 300: sys.exit(f'WIKI 只讀到 {len(wiki)} 樣，格式可能改了，沒有更新檔案')
    en = {r[0].strip(): r[2].strip() for r in rows('lang_table.csv') if len(r) > 2}
    alias = {r[0].strip(): r[1].strip() for r in rows('name_aliases.csv') if len(r) > 1}
    out, miss = [], []
    for r in rows('nightwave_baro.csv'):
        if r[0].strip() != "Baro Ki'Teer" or not r[1].strip(): continue
        n = alias.get(r[1].strip(), r[1].strip()); e = en.get(n, '')
        d = wiki.get(SAME.get(e, e).lower())
        if d: out.append([n, e, d])
        else: miss.append(f'{n} ({e})')
    with open(os.path.join(M, 'baro_last.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['商品名', '英文', '上次帶來']); w.writerows(out)
    print(f'baro_last.csv：{len(out)} 樣｜最近一次 {max(r[2] for r in out if r[2] != ALWAYS)}')
    if miss: print('WIKI 找不到：' + '、'.join(miss))
