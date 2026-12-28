import json,datetime as dt
from nr_api import get_api
a=get_api('스토어스토리')
F=["impCnt","clkCnt","salesAmt","ctr","cpc","avgRnk","ccnt","convAmt","crto","ror"]
cid='cmp-a001-02-000000010746817'
gids=['grp-a001-02-000000068790688','grp-a001-02-000000068969170']
today=dt.date(2026,12,23)
def s(ids,since,until): return a.stats(ids,F,since,until)
for lbl,d in [('30d',30),('7d',7),('90d',90)]:
    since=(today-dt.timedelta(days=d)).isoformat(); until=(today-dt.timedelta(days=1)).isoformat()
    print(lbl,since,until)
    for r in s([cid],since,until)+s(gids,since,until): print(' ',r)
# daily for campaign last 30d
print('daily')
for i in range(30,0,-1):
    d=(today-dt.timedelta(days=i)).isoformat()
    r=s([cid],d,d)
    if r and r[0].get('impCnt'): print(d,{k:r[0].get(k) for k in ['impCnt','clkCnt','salesAmt','ccnt','convAmt','avgRnk']})
# ads
ads={}
for g in gids:
    ads[g]=a.req('GET','/ncc/ads',params={'nccAdgroupId':g}) or []
    for ad in ads[g]:
        rd=ad.get('referenceData',{}); at=ad.get('adAttr',{})
        print('AD',g[-4:],ad['nccAdId'],ad.get('userLock'),ad.get('status'),rd.get('productName'),rd.get('mallProductId'),rd.get('lowPrice') or rd.get('price'),at.get('bidAmt'),at.get('useGroupBidAmt'))
json.dump(ads,open('ss_ads.json','w'),ensure_ascii=False)
