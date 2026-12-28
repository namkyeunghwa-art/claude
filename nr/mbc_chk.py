import json,sys
from nr_api import get_api
from concurrent.futures import ThreadPoolExecutor
name=sys.argv[1];a=get_api(name);out={'camps':[],'groups':[],'kws':[]}
for c in a.campaigns():
    out['camps'].append({k:c.get(k) for k in ['nccCampaignId','name','campaignTp','userLock','status','regTm','editTm','dailyBudget','useDailyBudget']})
    gs=a.adgroups(c['nccCampaignId'])
    for g in gs: out['groups'].append({'cid':c['nccCampaignId'],'camp':c['name'],**{k:g.get(k) for k in ['nccAdgroupId','name','userLock','status','regTm','editTm','bidAmt','dailyBudget','useDailyBudget']}})
    def kw(g): return g,a.keywords(g['nccAdgroupId'])
    with ThreadPoolExecutor(6) as ex:
        for g,ks in ex.map(kw,gs):
            for k in ks: out['kws'].append({'camp':c['name'],'grp':g['name'],'kw':k['keyword'],'lock':k.get('userLock'),'bid':k.get('bidAmt'),'useG':k.get('useGroupBidAmt'),'regTm':k.get('regTm'),'editTm':k.get('editTm'),'id':k['nccKeywordId']})
json.dump(out,open(f'mbcchk_{name}.json','w'),ensure_ascii=False)
print(name,len(out['camps']),len(out['groups']),len(out['kws']))
