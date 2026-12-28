import json
from nr_api import get_api
a=get_api('창고')
import time, requests
_req=a.req
def req(*x,**k):
    for i in range(6):
        try: return _req(*x,**k)
        except requests.exceptions.RequestException:
            time.sleep(3+i*3)
    return _req(*x,**k)
a.req=req
pref=["688524117","763889417","515015354","109155241","567452150","665744491","131685107","660615366","990843562","101933306","130915126","116760025","280489709","128975339","102102162","589370596","567373152","137513386","735664121","724536729","550595770","418686187","137404370","605470203","589422026","577518042","132219870","126660708"]
hits=[]
for c in a.campaigns():
    if c["campaignTp"]!="SHOPPING": continue
    for g in a.adgroups(c["nccCampaignId"]):
        for ad in a.req("GET","/ncc/ads",params={"nccAdgroupId":g["nccAdgroupId"]}) or []:
            rd=ad.get("referenceData") or {}; pid=str(rd.get("mallProductId") or "")
            for p in pref:
                if pid.startswith(p):
                    at=ad.get("adAttr") or {}
                    hits.append(dict(pref=p,pid=pid,id=ad["nccAdId"],name=rd.get("productName"),cmp=c["name"],grp=g["name"],grpbid=g.get("bidAmt"),bid=at.get("bidAmt"),usegrp=at.get("useGroupBidAmt"),on=not ad.get("userLock"),cmpon=not c.get("userLock"),grpon=not g.get("userLock"),status=ad.get("status")))
json.dump(hits,open('cg_cpc_hits.json','w'),ensure_ascii=False)
print(len(hits))
