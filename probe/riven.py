import json,time,urllib.request,urllib.error,gzip
def get(u,**h):
    time.sleep(5 if 'auctions' in u else 1)
    H={'User-Agent':'WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)','Accept':'application/json','Language':'zh-hant','Platform':'pc','Crossplay':'true',**h}
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40);b=r.read().decode('utf8','replace')
        try: return {'lm':r.headers.get('Last-Modified'),'data':json.loads(b)}
        except ValueError: return {'text':b}
    except urllib.error.HTTPError as e: return {'http':e.code,'body':e.read()[:300].decode('utf8','replace')}
    except Exception as e: return {'err':repr(e)}
o={}
V='https://api.warframe.market'
o['weapons']=get(V+'/v2/riven/weapons');o['attrs']=get(V+'/v2/riven/attributes')
o['DE']=get('https://www-static.warframe.com/repos/weeklyRivensPC.json')
seen={};log=[]
for pol in ('madurai','vazarin','naramon'):
    for rr in ('re_rolls_max=0','re_rolls_min=1'):
        for srt in ('price_asc','price_desc'):
            q=get(f'{V}/v1/auctions/search?type=riven&weapon_url_name=torid&polarity={pol}&{rr}&sort_by={srt}')
            A=((q.get('data') or {}).get('payload') or {}).get('auctions') or []
            log.append([pol,rr,srt,len(A),q.get('http'),q.get('body')])
            for x in A:
                x['owner']={k:(x.get('owner') or {}).get(k) for k in ('status','platform','crossplay','reputation')}
                x.pop('note_raw',None);x.pop('note',None);seen[x['id']]=x
o['log']=log;o['auctions']=list(seen.values())
gzip.open('probe/riven.json.gz','wt').write(json.dumps(o,ensure_ascii=False))
