import json,datetime as dt
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,matplotlib.dates as md,matplotlib.ticker as mt
from matplotlib import font_manager as fm
fp=[f for f in fm.findSystemFonts() if 'wqy-zenhei' in f.lower()]
fm.fontManager.addfont(fp[0]);plt.rcParams['font.family']=fm.FontProperties(fname=fp[0]).get_name()
o=json.load(open('iv_yoy.json'))
td=sorted(o['ty']);ld=sorted(o['ly']);x=[dt.date.fromisoformat(d) for d in td]
ti=[o['ty'][d]['impCnt'] for d in td];li=[o['ly'][d]['impCnt'] for d in ld]
ts=[o['ty_pur'][d]['amt'] for d in td];ls=[o['ly'][d]['convAmt'] for d in ld]
tc=[o['ty'][d]['salesAmt'] for d in td];lc=[o['ly'][d]['salesAmt'] for d in ld]
def ma(v):return [sum(v[max(0,k-6):k+1])/len(v[max(0,k-6):k+1]) for k in range(len(v))]
fig,(a1,a2)=plt.subplots(2,1,figsize=(12,8.5),dpi=150,sharex=True)
a1.plot(x,ti,color='#9ecae1',lw=1);a1.plot(x,ma(ti),color='#08519c',lw=2.4,label=f'올해 노출 (합계 {sum(ti):,})')
a1.plot(x,li,color='#d9d9d9',lw=1);a1.plot(x,ma(li),color='#737373',lw=2.4,ls='--',label=f'작년 노출 (합계 {sum(li):,})')
a1.set_title(f'아이보리 노출 — 올해 11/23~12/22 vs 작년 동기간 ({(sum(ti)/sum(li)-1)*100:+.0f}%)',fontsize=13,weight='bold')
a1.legend(loc='upper left');a1.grid(alpha=.3);a1.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p:f'{v:,.0f}'));a1.set_ylim(0)
a2.plot(x,ts,color='#fdae6b',lw=1);a2.plot(x,ma(ts),color='#d94801',lw=2.4,label=f'올해 구매매출 (합계 {sum(ts)/1e6:,.1f}백만)')
a2.plot(x,ls,color='#d9d9d9',lw=1);a2.plot(x,ma(ls),color='#737373',lw=2.4,ls='--',label=f'작년 구매매출 (합계 {sum(ls)/1e6:,.1f}백만)')
a2.set_title(f'아이보리 광고 구매매출 — 올해 vs 작년 동기간 ({(sum(ts)/sum(ls)-1)*100:+.0f}%)',fontsize=13,weight='bold')
a2.legend(loc='upper left');a2.grid(alpha=.3);a2.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p:f'{v/1e6:,.0f}백만'));a2.set_ylim(0)
a2.xaxis.set_major_formatter(md.DateFormatter('%m/%d'))
fig.text(0.01,0.005,'굵은선=7일 이동평균, 얇은선=일별 · 작년은 같은 날짜(2025-11-23~12-22) 기준',fontsize=9,color='#555')
plt.tight_layout(rect=(0,0.02,1,1));p='/home/user/아이보리_노출매출_전년비교_20261223.png';plt.savefig(p);print(p)
import openpyxl
from openpyxl.styles import Font,PatternFill
wb=openpyxl.Workbook();s=wb.active;s.title='요약'
def row(n,tv,lv,fmt=None):s.append([n,tv,lv,(tv/lv-1) if lv else None])
s.append(['아이보리 올해(2026-11-23~12-22) vs 작년(2025-11-23~12-22)']);s.append([])
s.append(['지표','올해','작년','증감률'])
T=lambda k:sum(o['ty'][d][k] for d in td);L=lambda k:sum(o['ly'][d][k] for d in ld)
row('노출',T('impCnt'),L('impCnt'));row('클릭',T('clkCnt'),L('clkCnt'));row('광고비',T('salesAmt'),L('salesAmt'))
row('구매매출',sum(ts),sum(ls));row('ROAS(%)',round(sum(ts)/T('salesAmt')*100),round(sum(ls)/L('salesAmt')*100))
row('CTR(%)',round(T('clkCnt')/T('impCnt')*100,2),round(L('clkCnt')/L('impCnt')*100,2));row('CPC',round(T('salesAmt')/T('clkCnt')),round(L('salesAmt')/L('clkCnt')))
for r in range(4,11): s.cell(r,4).number_format='0.0%'
for c in 'BC':
  for r in range(4,11): s[f'{c}{r}'].number_format='#,##0.##'
s.append([]);s.append(['※ 작년 데이터는 현재 남아 있는 캠페인 기준입니다(삭제된 캠페인은 조회 불가).'])
s.append(['※ 올해 매출은 구매완료만. 작년은 당시 계정에 구매완료 전환만 잡혀 있어 같은 기준입니다(2025-12-24~31 보고서로 확인).'])
s2=wb.create_sheet('일별비교');s2.append(['올해 날짜','작년 날짜','올해 노출','작년 노출','올해 광고비','작년 광고비','올해 구매매출','작년 구매매출'])
for k in range(len(td)): s2.append([td[k],ld[k],ti[k],li[k],tc[k],lc[k],ts[k],ls[k]])
for sh in (s,s2):
  for col in sh.columns: sh.column_dimensions[col[0].column_letter].width=15
  for c in sh[3 if sh.title=='요약' else 1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='DDEBF7')
for r in s2.iter_rows(min_row=2):
  for c in r[2:]: c.number_format='#,##0'
wb.save('/home/user/아이보리_노출매출_전년비교_20261223.xlsx')
for r in s.iter_rows(min_row=4,max_row=10,values_only=True):print(r)
