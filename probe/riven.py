import json,time,urllib.request,urllib.error,gzip
def get(u,**h):
    time.sleep(4 if 'auctions' in u else 1)
    H={'User-Agent':'WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)','Accept':'application/json','Language':'zh-hant','Platform':'pc','Crossplay':'true',**h}
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40);b=r.read().decode('utf8','replace')
        try: return {'lm':r.headers.get('Last-Modified'),'data':json.loads(b)}
        except ValueError: return {'text':b[:500]}
    except urllib.error.HTTPError as e: return {'http':e.code,'body':e.read()[:300].decode('utf8','replace')}
    except Exception as e: return {'err':repr(e)}
o={}
V='https://api.warframe.market'
o['weapons']=get(V+'/v2/riven/weapons');o['attrs']=get(V+'/v2/riven/attributes')
o['DE']=get('https://www-static.warframe.com/repos/weeklyRivensPC.json')
for w in ('torid','kuva_nukor','burston'):
    o['v1_'+w]=get(f'{V}/v1/auctions/search?type=riven&weapon_url_name={w}&sort_by=price_asc')
o['v2_contracts']=get(V+'/v2/contracts/search?type=riven&weapon=torid')
for k in o:
    if k.startswith('v1_'):
        for a in ((o[k].get('data') or {}).get('payload') or {}).get('auctions') or []:
            a['owner']={q:(a.get('owner') or {}).get(q) for q in ('status','platform','crossplay')}
gzip.open('probe/riven.json.gz','wt').write(json.dumps(o,ensure_ascii=False))
