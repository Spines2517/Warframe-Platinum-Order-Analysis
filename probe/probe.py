import json,time,urllib.request,urllib.error,collections,gzip
B='https://api.warframe.market/v2'
def get(p,**h):
    time.sleep(.5)
    H={'User-Agent':'WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)','Accept':'application/json','Language':'zh-hant','Platform':'pc',**h}
    try: return json.load(urllib.request.urlopen(urllib.request.Request(B+p,headers=H),timeout=40))
    except urllib.error.HTTPError as e: return {'http':e.code,'body':e.read()[:300].decode('utf8','replace')}
o={'versions':get('/versions')}
it=get('/items')['data']; o['items']=it
o['langs']={l:sorted(get('/items',Language=l)['data'][0]['i18n']) for l in ('zh-hans','zh-hant,zh-hans')}
kinds=collections.defaultdict(list)
for x in it:
    k=(tuple(x.get('subtypes') or ()),x.get('maxAmberStars') is not None,x.get('maxCharges') is not None)
    if k!=((),False,False): kinds[k].append(x)
o['orders']={}
pick=[x for v in kinds.values() for x in v[:2]]+[x for x in it if 'relic' in x['tags']][::60]+[x for x in it if 'ayatan_sculpture' in x['tags']][:4]+[x for x in it if x.get('maxRank')][::300]
for x in pick:
    s=x['slug']
    if s in o['orders']: continue
    o['orders'][s]={c:get('/orders/item/'+s,Crossplay=c) for c in ('false','true')}
o['one']=[get('/item/'+x['slug']) for x in pick[:6]]
for r in o['orders'].values():
    for q in r.values():
        for z in q.get('data') or []:
            u=z.get('user') or {}; z['user']={k:u.get(k) for k in ('status','platform','crossplay')}
gzip.open('probe/out.json.gz','wt').write(json.dumps(o,ensure_ascii=False))
