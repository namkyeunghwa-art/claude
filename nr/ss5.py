import json,time,datetime as dt,requests
from nr_api import get_api
a=get_api('스토어스토리')
rows=[]
today=dt.date(2026,12,23)
def one(d):
    for t in range(3):
        try:
            r=a.req('POST','/stat-reports',body={'reportTp':'SHOPPINGKEYWORD_DETAIL','statDt':d+'T00:00:00.000Z'})
            jid=r['reportJobId']
            for _ in range(40):
                j=a.req('GET',f'/stat-reports/{jid}')
                if j['status'] in('BUILT','NONE','ERROR','AGGREGATING_FAIL'):break
                time.sleep(1.5)
            txt=''
            if j['status']=='BUILT':
                txt=requests.get(j['downloadUrl'],headers=a._headers('GET','/report-download'),timeout=30).text
            try:a.req('DELETE',f'/stat-reports/{jid}')
            except Exception:pass
            return txt
        except Exception as e:
            time.sleep(3+3*t)
    return None
for i in range(30,0,-1):
    d=(today-dt.timedelta(days=i)).isoformat()
    t=one(d)
    if t is None: print('FAIL',d); continue
    for ln in t.strip().splitlines():
        if ln: rows.append(ln.split('\t'))
json.dump(rows,open('ss_kw30.json','w'))
print(len(rows))
