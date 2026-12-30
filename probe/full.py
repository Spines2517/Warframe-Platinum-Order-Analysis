# 單一武器：條件分到每一格不滿 100 筆為止，測試能不能抓完整
import json,time,urllib.request,urllib.error,gzip
T0=time.time();seen={};log=[];capped=[]
def q(pol,lo,hi,m0,m1,srt):
    u=f'https://api.warframe.market/v1/auctions/search?type=riven&weapon_url_name=torid&polarity={pol}&re_rolls_min={lo}&re_rolls_max={hi}&mastery_rank_min={m0}&mastery_rank_max={m1}&sort_by={srt}'
    for t in range(3):
        time.sleep(4)
        try:
            A=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)','Platform':'pc','Crossplay':'true'}),timeout=40))['payload']['auctions'];break
        except urllib.error.HTTPError as e: log.append([u,e.code]);A=None;time.sleep(15)
    if A is None: return None
    ok=all(lo<=(x['item'].get('re_rolls') or 0)<=hi and m0<=x['item']['mastery_level']<=m1 and x['item']['polarity']==pol for x in A)
    for x in A:
        x['owner']={k:(x.get('owner') or {}).get(k) for k in ('status','platform')}
        x.pop('note',None);x.pop('note_raw',None);seen[x['id']]=x
    log.append([pol,lo,hi,m0,m1,srt,len(A),ok]);return len(A)
def go(pol,lo,hi,m0,m1):
    if time.time()-T0>780: capped.append(['time',pol,lo,hi,m0,m1]);return
    n=q(pol,lo,hi,m0,m1,'price_asc')
    if n is None: capped.append(['err',pol,lo,hi,m0,m1]);return
    if n<100: return
    before=len(seen);n2=q(pol,lo,hi,m0,m1,'price_desc')
    if n2 is not None and len(seen)-before<100: return   # 由低到高、由高到低的 100 筆有重疊 → 已經涵蓋全部
    if m0<m1: m=(m0+m1)//2;go(pol,lo,hi,m0,m);go(pol,lo,hi,m+1,m1)
    elif lo<hi: r=lo+max(0,min((hi-lo)//2,max(lo,5)));go(pol,lo,r,m0,m1);go(pol,r+1,hi,m0,m1)
    else: capped.append(['cap',pol,lo,hi,m0,m1])
for pol in ('madurai','vazarin','naramon'):
    go(pol,0,0,8,16);go(pol,1,9999,8,16)
json.dump({'sec':round(time.time()-T0),'requests':len(log),'capped':capped,'log':log,'n':len(seen)},open('probe/full_log.json','w'))
gzip.open('probe/full.json.gz','wt').write(json.dumps(list(seen.values()),ensure_ascii=False))
print(time.time()-T0,len(log),len(seen),capped)
