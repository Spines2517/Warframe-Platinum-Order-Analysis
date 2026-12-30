# 單一武器：條件分到每一格不滿 100 筆為止，測試能不能抓完整
import json,time,urllib.request,urllib.error,gzip
WPN='';T0=time.time();seen={};log=[];capped=[]
def q(pol,lo,hi,m0,m1,srt):
    u=f'https://api.warframe.market/v1/auctions/search?type=riven&weapon_url_name={WPN}&polarity={pol}&re_rolls_min={lo}&re_rolls_max={hi}&mastery_rank_min={m0}&mastery_rank_max={m1}&sort_by={srt}'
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
    log.append([pol,lo,hi,m0,m1,srt,len(A),ok]);return {x['id'] for x in A}
def go(pol,lo,hi,m0,m1):
    if time.time()-T0>780: capped.append(['time',pol,lo,hi,m0,m1]);return
    a=q(pol,lo,hi,m0,m1,'price_asc')
    if a is None: capped.append(['err',pol,lo,hi,m0,m1]);return
    if len(a)<100: return
    b=q(pol,lo,hi,m0,m1,'price_desc')
    if b is not None and a&b: return   # 由低到高、由高到低的 100 筆有重疊 → 已經涵蓋全部
    if m0<m1: m=(m0+m1)//2;go(pol,lo,hi,m0,m);go(pol,lo,hi,m+1,m1)
    elif lo<hi: r=lo+max(0,min((hi-lo)//2,max(lo,5)));go(pol,lo,r,m0,m1);go(pol,r+1,hi,m0,m1)
    else: capped.append(['cap',pol,lo,hi,m0,m1])
def goall():
    # 先整把查，滿了才按極性、再按段位／洗卡次數細分
    def one(srt):
        time.sleep(4);u=f'https://api.warframe.market/v1/auctions/search?type=riven&weapon_url_name={WPN}&sort_by={srt}'
        A=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WFM-Searcher/1.0 (+https://github.com/Spines2517/Warframe-Platinum-Order-Analysis)','Platform':'pc','Crossplay':'true'}),timeout=40))['payload']['auctions'];log.append(srt)
        for x in A: seen[x['id']]=0
        return {x['id'] for x in A}
    a=one('price_asc')
    if len(a)<100 or a&one('price_desc'): return
    for pol in ('madurai','vazarin','naramon'): go(pol,0,9999,8,16)
res=[]
for WPN in ['dual_heat_swords', 'lacera', 'akvasto', 'azothane', 'venato', 'sampotes', 'arca_plasmor', 'epitaph', 'phantasma', 'laetum']:
    seen={};log=[];capped=[];t=time.time()
    if t-T0>760: break
    goall();res.append([WPN,len(seen),len(log),round(time.time()-t),capped]);print(res[-1],flush=True)
json.dump(res,open('probe/measure.json','w'))
