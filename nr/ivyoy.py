import json,datetime as dt,collections as C
from nr_api import get_api
import ivrep
a=get_api('아이보리');cs=a.campaigns();ids=[c['nccCampaignId'] for c in cs]
F=['impCnt','clkCnt','salesAmt','ccnt','convAmt']
out={'ty':{},'ly':{},'ty_pur':{}, 'lyref':{}}
for i in range(30):
    d=dt.date(2026,11,23)+dt.timedelta(days=i);l=dt.date(2025,11,23)+dt.timedelta(days=i)
    for key,day in [('ty',d),('ly',l)]:
        r=a.stats(ids,F,day.isoformat(),day.isoformat())
        out[key][day.isoformat()]={k:sum(x.get(k,0) or 0 for x in r) for k in F}
    st,t=ivrep.rep('AD_CONVERSION',d.isoformat())
    n=amt=0;tot=0
    for ln in t.strip().splitlines():
        x=ln.split('\t')
        if len(x)>12:
            tot+=int(x[12])
            if x[10]=='purchase': n+=int(x[11]);amt+=int(x[12])
    out['ty_pur'][d.isoformat()]={'n':n,'amt':amt,'all':tot,'st':st}
# LY purchase-share reference: earliest available 2025-12-24..12-31
for i in range(8):
    d=(dt.date(2025,12,24)+dt.timedelta(days=i)).isoformat()
    st,t=ivrep.rep('AD_CONVERSION',d);amt=tot=0
    for ln in t.strip().splitlines():
        x=ln.split('\t')
        if len(x)>12:
            tot+=int(x[12])
            if x[10]=='purchase':amt+=int(x[12])
    out['lyref'][d]={'pur':amt,'all':tot,'st':st}
json.dump(out,open('iv_yoy.json','w'),ensure_ascii=False)
print('ok')
