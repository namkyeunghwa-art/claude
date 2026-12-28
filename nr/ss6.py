import json,collections as C,datetime as dt
from nr_api import get_api
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
a=get_api('스토어스토리')
F=["impCnt","clkCnt","salesAmt","avgRnk"]
conv=json.load(open('ss_conv90.json'));kw=json.load(open('ss_kw30.json'))
cid='cmp-a001-02-000000010746817'
today=dt.date(2026,12,23)
pur=C.defaultdict(lambda:[0,0]);cart=C.defaultdict(lambda:[0,0])
for x in conv:
    t=pur if x[10]=='purchase' else cart if x[10]=='add_to_cart' else None
    if t is not None: t[x[0]][0]+=int(x[11]);t[x[0]][1]+=int(x[12])
daily=[]
for i in range(30,0,-1):
    d=today-dt.timedelta(days=i);ds=d.isoformat()
    s=(a.stats([cid],F,ds,ds) or [{}])[0];k=d.strftime('%Y%m%d')
    daily.append([ds,s.get('impCnt',0),s.get('clkCnt',0),s.get('salesAmt',0),cart[k][0],pur[k][0],pur[k][1]])
def win(lo,hi):
    r=[x for x in daily if lo<=x[0]<=hi];imp=sum(x[1] for x in r);clk=sum(x[2] for x in r);cost=sum(x[3] for x in r);n=sum(x[5] for x in r);amt=sum(x[6] for x in r);ct=sum(x[4] for x in r)
    return [imp,clk,round(clk/imp*100,2) if imp else 0,cost,round(cost/clk) if clk else 0,ct,n,amt,round(amt/cost*100) if cost else 0]
W=[('최근 30일 (11/23~12/22)','2026-11-23','2026-12-22'),('전반 16일 (11/23~12/8)','2026-11-23','2026-12-08'),('후반 14일 (12/9~12/22)','2026-12-09','2026-12-22'),('최근 7일 (12/16~12/22)','2026-12-16','2026-12-22')]
wb=openpyxl.Workbook();ws=wb.active;ws.title='요약'
H=['기간','노출','클릭','CTR(%)','광고비','CPC','장바구니','구매건수','구매매출','ROAS(%)']
ws.append(['스토어스토리(화백솔트 용융소금) 쇼핑검색광고 성과 — 매출·ROAS는 구매완료 기준']);ws.append([]);ws.append(H)
for l,lo,hi in W:
    v=win(lo,hi);ws.append([l]+v);print(l,v)
ws2=wb.create_sheet('일별');ws2.append(['날짜','노출','클릭','광고비','장바구니','구매건수','구매매출'])
for r in daily: ws2.append(r)
k=C.defaultdict(lambda:[0,0,0])
dev=C.defaultdict(lambda:[0,0,0])
for x in kw:
    v=k[x[4]];v[0]+=int(x[11]);v[1]+=int(x[12]);v[2]+=int(x[13])
    d=dev['PC' if x[10]=='P' else '모바일'];d[0]+=int(x[11]);d[1]+=int(x[12]);d[2]+=int(x[13])
ws3=wb.create_sheet('검색어(30일)');ws3.append(['검색어','노출','클릭','광고비','광고비비중(%)'])
T=sum(v[2] for v in k.values())
for q,v in sorted(k.items(),key=lambda z:(-z[1][2],-z[1][0])):
    if v[0]>=5 or v[2]>0: ws3.append([q]+v+[round(v[2]/T*100,1) if T else 0])
ws4=wb.create_sheet('기기별(30일)');ws4.append(['기기','노출','클릭','광고비'])
for d,v in dev.items(): ws4.append([d]+v);print(d,v)
for w in wb.worksheets:
    for c in w[3 if w.title=='요약' else 1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='DDEBF7')
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=14
wb['요약'].column_dimensions['A'].width=26;wb['검색어(30일)'].column_dimensions['A'].width=24
p='/home/user/스토어스토리_쇼핑광고_성과점검_20261223.xlsx';wb.save(p);print(p)
