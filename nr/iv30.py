import json,datetime as dt
from nr_api import get_api
a=get_api('아이보리')
cs=a.campaigns()
ids=[c['nccCampaignId'] for c in cs]
nm={c['nccCampaignId']:(c['name'],c['campaignTp']) for c in cs}
today=dt.date(2026,12,23);rows=[]
for i in range(30,0,-1):
    d=(today-dt.timedelta(days=i)).isoformat()
    for r in a.stats(ids,["impCnt","clkCnt","salesAmt"],d,d):
        if r.get('impCnt'): rows.append([d,nm[r['id']][0],nm[r['id']][1],r['impCnt'],r.get('clkCnt',0),r.get('salesAmt',0)])
json.dump(rows,open('iv30.json','w'),ensure_ascii=False)
import collections as C
t=C.Counter();k=C.Counter()
for r in rows:t[r[0]]+=r[3];k[(r[2],r[1])]+=r[3]
for d in sorted(t):print(d,t[d])
for x,v in k.most_common():print(x,v)
