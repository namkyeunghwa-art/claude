import json,datetime as dt
from nr_api import get_api
a=get_api('스토어스토리')
G=['grp-a001-02-000000068790688','grp-a001-02-000000068969170']
ts=dt.datetime.utcnow().strftime('%Y%m%d_%H%M')
bk={'ads':{},'restrict':{}}
for g in G:
    bk['ads'][g]=a.req('GET','/ncc/ads',params={'nccAdgroupId':g})
    try: bk['restrict'][g]=a.req('GET',f'/ncc/adgroups/{g}/restricted-keywords',params={'type':'KEYWORD_PLUS_RESTRICT'})
    except Exception as e: bk['restrict'][g]=str(e)
p=f'/home/user/.nr_backup/스토어스토리_변경전_{ts}.json'
json.dump(bk,open(p,'w'),ensure_ascii=False,indent=1);print(p)
for g in G: print(g[-4:],bk['restrict'][g])
