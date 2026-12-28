import json,sys,datetime as dt,requests,time
from nr_api import get_api
name=sys.argv[1];a=get_api(name)
def rep(d):
    for t in range(3):
        try:
            r=a.req('POST','/stat-reports',body={'reportTp':'AD_CONVERSION','statDt':d+'T00:00:00.000Z'});jid=r['reportJobId']
            for _ in range(60):
                j=a.req('GET',f'/stat-reports/{jid}')
                if j['status'] in('BUILT','NONE','ERROR','AGGREGATING_FAIL'):break
                time.sleep(1.5)
            txt=requests.get(j['downloadUrl'],headers=a._headers('GET','/report-download'),timeout=60).text if j['status']=='BUILT' else ''
            try:a.req('DELETE',f'/stat-reports/{jid}')
            except Exception:pass
            return j['status'],txt
        except Exception as e:
            if '10004' in str(e): return 'NODATA',''
            time.sleep(3+3*t)
    return 'FAIL',''
ids=[c['nccCampaignId'] for c in a.campaigns()]
out={}
for i in range(30,0,-1):
    d=(dt.date(2026,12,23)-dt.timedelta(days=i)).isoformat()
    r=a.stats(ids,['impCnt','clkCnt','salesAmt'],d,d) if ids else []
    st,t=rep(d);n=amt=0
    for ln in t.strip().splitlines():
        x=ln.split('\t')
        if len(x)>12 and x[10]=='purchase': n+=int(x[11]);amt+=int(x[12])
    out[d]={'imp':sum(x.get('impCnt',0) or 0 for x in r),'cost':sum(x.get('salesAmt',0) or 0 for x in r),'pur':n,'amt':amt,'st':st}
json.dump(out,open(f'multi_{name}.json','w'),ensure_ascii=False)
print(name,sum(v['imp'] for v in out.values()),sum(v['pur'] for v in out.values()),{v['st'] for v in out.values()})
