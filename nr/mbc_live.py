import json,time
from nr_api import get_api
ts=time.strftime('%Y%m%d_%H%M%S');res={}
for n in ['중구점','둔산점','서구점']:
    a=get_api(n)
    c=[c for c in a.campaigns() if '1224' in c['name']][0]
    gs=a.adgroups(c['nccCampaignId'])
    json.dump({'campaign':c,'adgroups':gs},open(f'/home/user/.nr_backup/mbc_{n}_1224_before_{ts}.json','w'),ensure_ascii=False)
    ok=0;fail=[]
    for g in gs:
        if not g.get('userLock'): ok+=1;continue
        g2=dict(g);g2['userLock']=False
        try: a.req('PUT',f"/ncc/adgroups/{g['nccAdgroupId']}",params={'fields':'userLock'},body=g2);ok+=1
        except Exception as e: fail.append((g['name'],str(e)[:150]))
    c2=dict(c);c2['userLock']=False
    try: a.req('PUT',f"/ncc/campaigns/{c['nccCampaignId']}",params={'fields':'userLock'},body=c2);cs='ON'
    except Exception as e: cs='FAIL '+str(e)[:150]
    # verify
    c3=[x for x in a.campaigns() if x['nccCampaignId']==c['nccCampaignId']][0]
    g3=a.adgroups(c['nccCampaignId'])
    res[n]=dict(camp=c['name'],camp_lock=c3.get('userLock'),camp_status=c3.get('status'),budget=c3.get('dailyBudget'),groups_on=sum(1 for g in g3 if not g.get('userLock')),groups=len(g3),fail=fail,cs=cs)
    print(n,res[n])
