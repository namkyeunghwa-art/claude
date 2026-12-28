import json,sys
from nr_api import get_api
from concurrent.futures import ThreadPoolExecutor
TP={'WEB_SITE':'파워링크','SHOPPING':'쇼핑검색','BRAND_SEARCH':'브랜드검색','PLACE':'플레이스','POWER_CONTENTS':'파워컨텐츠'}
def run(name):
    a=get_api(name);rows=[]
    for c in a.campaigns():
        cs='OFF' if c.get('userLock') else 'ON'
        gs=a.adgroups(c['nccCampaignId'])
        def kw(g): return g,a.keywords(g['nccAdgroupId'])
        with ThreadPoolExecutor(6) as ex:
            for g,ks in ex.map(kw,gs):
                gst='OFF' if g.get('userLock') else 'ON'
                if not ks: rows.append([name,TP.get(c.get('campaignTp'),c.get('campaignTp')),c['name'],cs,g['name'],gst,g.get('bidAmt'),'','','','',''])
                for k in ks:
                    rows.append([name,TP.get(c.get('campaignTp'),c.get('campaignTp')),c['name'],cs,g['name'],gst,g.get('bidAmt'),k['keyword'],'OFF' if k.get('userLock') else 'ON','그룹입찰가' if k.get('useGroupBidAmt') else k.get('bidAmt'),k.get('status'),k.get('nccKeywordId')])
    json.dump(rows,open(f'mbc_{name}.json','w'),ensure_ascii=False);print(name,len(rows))
run(sys.argv[1])
