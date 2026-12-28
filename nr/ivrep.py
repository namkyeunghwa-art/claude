import json,time,sys,requests,datetime as dt
from nr_api import get_api
a=get_api('아이보리')
def rep(tp,d):
    for t in range(3):
        try:
            r=a.req('POST','/stat-reports',body={'reportTp':tp,'statDt':d+'T00:00:00.000Z'})
            jid=r['reportJobId']
            for _ in range(60):
                j=a.req('GET',f'/stat-reports/{jid}')
                if j['status'] in('BUILT','NONE','ERROR','AGGREGATING_FAIL'):break
                time.sleep(1.5)
            txt=''
            if j['status']=='BUILT':
                txt=requests.get(j['downloadUrl'],headers=a._headers('GET','/report-download'),timeout=60).text
            try:a.req('DELETE',f'/stat-reports/{jid}')
            except Exception:pass
            return j['status'],txt
        except Exception as e:
            err=str(e);time.sleep(3+3*t)
    return 'FAIL:'+err[:100],''
if __name__=='__main__':
    for d in sys.argv[1:]:
        for tp in ['AD','AD_CONVERSION']:
            s,t=rep(tp,d);print(d,tp,s,len(t.splitlines()));print(t.splitlines()[:2])
