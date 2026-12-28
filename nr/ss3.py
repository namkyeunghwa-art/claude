import json,time,datetime as dt,sys
from nr_api import get_api
a=get_api('스토어스토리')
d=sys.argv[1]
r=a.req('POST','/stat-reports',body={'reportTp':'AD_CONVERSION','statDt':d+'T00:00:00.000Z'})
jid=r['reportJobId']
for _ in range(30):
    j=a.req('GET',f'/stat-reports/{jid}')
    if j['status'] in('BUILT','NONE','ERROR','AGGREGATING_FAIL'):break
    time.sleep(2)
print(j['status'])
if j['status']=='BUILT':
    import requests
    url=j['downloadUrl']; uri='/report-download'
    h=a._headers('GET',uri)
    t=requests.get(url,headers=h).text
    print(t[:3000])
a.req('DELETE',f'/stat-reports/{jid}')
