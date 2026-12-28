import json,sys
from nr_api import get_api
a=get_api('스토어스토리')
print('bizmoney',a.bizmoney())
cs=a.campaigns()
out=[]
for c in cs:
    print('C',c['nccCampaignId'],c['campaignTp'],c['name'],c.get('userLock'),c.get('status'),c.get('dailyBudget'),c.get('useDailyBudget'))
    for g in a.adgroups(c['nccCampaignId']):
        print('  G',g['nccAdgroupId'],g.get('adgroupType'),g['name'],g.get('userLock'),g.get('status'),g.get('bidAmt'),g.get('dailyBudget'),g.get('pcChannelKey'),g.get('mobileChannelKey'))
        out.append({'c':c,'g':g})
json.dump(out,open('ss_struct.json','w'),ensure_ascii=False)
