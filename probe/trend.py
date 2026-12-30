import json,time,urllib.request,urllib.error,gzip,re
from concurrent.futures import ThreadPoolExecutor
UA='WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)'
def raw(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Platform':'pc','Crossplay':'true','Language':'zh-hant'}),timeout=40).read().decode('utf-8-sig','replace')
    except urllib.error.HTTPError as e: return f'HTTP {e.code} '+e.read()[:200].decode('utf8','replace')
    except Exception as e: return 'ERR '+repr(e)
def js(t):
    try: return json.loads(t)
    except ValueError:
        try: return json.loads(re.sub(r'(\n\s*)(\w+):',r'\1"\2":',t).replace("'",'"'))
        except ValueError: return t[:300]
o={};B='https://warframe-weekly-rivens-archive.pages.dev'
for f in ('dates.json','coverage.json','PC/dates.json'): o[f]=js(raw(f'{B}/{f}'))
wk=[f'2026_W{i}' for i in range(41,54)]
with ThreadPoolExecutor(4) as ex: o['weeks']=dict(zip(wk,ex.map(lambda w:js(raw(f'{B}/PC/{w}_weeklyRivensPC.json')),wk)))
o['now']=js(raw('https://www-static.warframe.com/repos/weeklyRivensPC.json'))
o['weapons']=W=js(raw('https://api.warframe.market/v2/riven/weapons'))['data']
V='https://api.warframe.market/v1/auctions'
a=js(raw(V));o['recent']=(a.get('payload',{}).get('auctions') if isinstance(a,dict) else a)
if isinstance(o['recent'],list): o['recent']=[(x['created'],x['item'].get('type'),x['item'].get('weapon_url_name')) for x in o['recent']]
S={x['i18n']['en']['name'].lower():x['slug'] for x in W};pop={}
for d in o['now']:
    if d['compatibility']: pop[d['compatibility'].lower()]=pop.get(d['compatibility'].lower(),0)+d['pop']
o['unmatched']=[n for n in pop if n not in S]
top=[S[n] for n in sorted(pop,key=pop.get,reverse=True) if n in S][:20]
o['list']={}
for s in top:
    for rr in ('re_rolls_max=0','re_rolls_min=1'):
        time.sleep(4);x=js(raw(f'{V}/search?type=riven&weapon_url_name={s}&{rr}&buyout_policy=direct&sort_by=price_asc'))
        o['list'][s+'|'+rr[9:12]]=[(q.get('buyout_price'),q['created'],q['updated'],(q.get('owner')or{}).get('status'),q['item'].get('re_rolls')) for q in x['payload']['auctions']] if isinstance(x,dict) else x
gzip.open('probe/trend.json.gz','wt').write(json.dumps(o,ensure_ascii=False))
