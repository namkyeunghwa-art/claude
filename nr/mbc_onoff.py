import json
from nr_api import get_api
TP={'WEB_SITE':'파워링크','SHOPPING':'쇼핑검색','BRAND_SEARCH':'브랜드검색','PLACE':'플레이스','POWER_CONTENTS':'파워컨텐츠'}
out=[]
for name in ['중구점','둔산점','서구점']:
    a=get_api(name)
    for c in a.campaigns():
        cs='OFF' if c.get('userLock') else 'ON'
        gs=a.adgroups(c['nccCampaignId'])
        if not gs: out.append([name,TP.get(c.get('campaignTp'),c.get('campaignTp')),c['name'],cs,c.get('status'),'','','','',''])
        for g in gs:
            out.append([name,TP.get(c.get('campaignTp'),c.get('campaignTp')),c['name'],cs,c.get('status'),g['name'],'OFF' if g.get('userLock') else 'ON',g.get('status'),g.get('pcChannelKey') and 'PC' or '',g.get('bidAmt')])
json.dump(out,open('mbc_onoff.json','w'),ensure_ascii=False)
from collections import Counter
for n in ['중구점','둔산점','서구점']:
    r=[x for x in out if x[0]==n]
    camps={(x[2],x[3]) for x in r}
    print(n,'캠페인',Counter(s for _,s in camps),'그룹',Counter(x[6] for x in r if x[5]))
