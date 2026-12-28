import json
from nr_api import get_api
a=get_api('스토어스토리')
G=['grp-a001-02-000000068790688','grp-a001-02-000000068969170']
# 2) negatives
KW=['소금물','공복소금물','천일염20KG','간수뺀천일염','구전죽염','조선은단구전죽염','신한소금','채정안소금']
for g in G:
    body=[{'nccAdgroupId':g,'keyword':k,'type':'EXP_SEARCH'} for k in KW]
    try:
        r=a.req('POST',f'/ncc/adgroups/{g}/restricted-keywords',body=body)
    except Exception as e: print('ERR',g,e)
    chk=a.req('GET',f'/ncc/adgroups/{g}/restricted-keywords',params={'type':'EXP_SEARCH'})
    print(g[-4:],sorted(x['keyword'] for x in chk))
