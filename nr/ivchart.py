import json,collections as C,datetime as dt
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib import font_manager as fm
fp=[f for f in fm.findSystemFonts() if 'wqy-zenhei' in f.lower() or 'wenquanyi' in f.lower()]
if fp: fm.fontManager.addfont(fp[0]); plt.rcParams['font.family']=fm.FontProperties(fname=fp[0]).get_name()
rows=json.load(open('iv30.json'))
tot=C.Counter();tp=C.defaultdict(C.Counter)
TN={'SHOPPING':'쇼핑검색','WEB_SITE':'파워링크','BRAND_SEARCH':'브랜드검색'}
for d,n,t,i,c,s in rows: tot[d]+=i; tp[TN.get(t,t)][d]+=i
ds=sorted(tot);x=[dt.date.fromisoformat(d) for d in ds];y=[tot[d] for d in ds]
n=len(y);xi=list(range(n));mx=sum(xi)/n;my=sum(y)/n
b=sum((a-mx)*(v-my) for a,v in zip(xi,y))/sum((a-mx)**2 for a in xi);a0=my-b*mx
trend=[a0+b*k for k in xi]
ma=[sum(y[max(0,k-6):k+1])/len(y[max(0,k-6):k+1]) if k>=6 else None for k in range(n)]
fig,(ax,ax2)=plt.subplots(2,1,figsize=(12,8),dpi=150,gridspec_kw={'height_ratios':[3,2]})
for xx in x:
    if xx.weekday()>=5: ax.axvspan(xx-dt.timedelta(hours=12),xx+dt.timedelta(hours=12),color='#eeeeee',zorder=0)
ax.bar(x,y,color='#9ecae1',label='일별 노출')
ax.plot([x[k] for k in range(n) if ma[k]],[m for m in ma if m],color='#08519c',lw=2.2,label='7일 이동평균')
ax.plot(x,trend,'--',color='#d94801',lw=2,label=f'추세선 (일 {b:+,.0f}회)')
ax.set_title('아이보리 최근 30일 노출 추세 (11/23~12/22)',fontsize=14,weight='bold')
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f'{v:,.0f}'))
ax.xaxis.set_major_formatter(md.DateFormatter('%m/%d'));ax.legend(loc='lower left');ax.grid(axis='y',alpha=.3)
ax.set_ylim(0,max(y)*1.15)
cols={'쇼핑검색':'#3182bd','파워링크':'#31a354','브랜드검색':'#e6550d'}
for k,v in tp.items(): ax2.plot(x,[v[d] for d in ds],marker='o',ms=3,label=k,color=cols.get(k))
ax2.set_title('유형별 일 노출',fontsize=12);ax2.legend(loc='upper left');ax2.grid(alpha=.3)
ax2.xaxis.set_major_formatter(md.DateFormatter('%m/%d'))
ax2.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f'{v:,.0f}'))
plt.tight_layout();p='/home/user/아이보리_노출추세_30일_20261223.png';plt.savefig(p);print(p)
# summary
w=lambda lo,hi:sum(tot[d] for d in ds if lo<=d<=hi)
print('slope',round(b),'start',round(trend[0]),'end',round(trend[-1]),'total',sum(y),'avg',round(my))
for l,lo,hi in [('11/23-29','2026-11-23','2026-11-29'),('11/30-12/6','2026-11-30','2026-12-06'),('12/7-13','2026-12-07','2026-12-13'),('12/14-20','2026-12-14','2026-12-20')]: print(l,w(lo,hi))
for k,v in tp.items(): print(k,sum(v.values()), sum(v[d] for d in ds[:15]), sum(v[d] for d in ds[15:]))
# excel
import openpyxl
from openpyxl.chart import LineChart,Reference
wb=openpyxl.Workbook();s=wb.active;s.title='일별노출'
s.append(['날짜','요일','전체 노출','7일 이동평균','추세선']+list(tp))
for k,d in enumerate(ds): s.append([d,'월화수목금토일'[x[k].weekday()],y[k],round(ma[k]) if ma[k] else None,round(trend[k])]+[tp[t][d] for t in tp])
ch=LineChart();ch.title='아이보리 30일 노출 추세';ch.height=9;ch.width=22
ch.add_data(Reference(s,min_col=3,max_col=5,min_row=1,max_row=n+1),titles_from_data=True);ch.set_categories(Reference(s,min_col=1,min_row=2,max_row=n+1))
s.add_chart(ch,'J2')
s2=wb.create_sheet('캠페인별')
cc=C.Counter();[cc.update({(TN.get(t,t),nm):i}) for d,nm,t,i,c,sa in rows]
s2.append(['유형','캠페인','30일 노출'])
for (t,nm),v in cc.most_common(): s2.append([t,nm,v])
for sh in (s,s2):
  for col in sh.columns: sh.column_dimensions[col[0].column_letter].width=14
s2.column_dimensions['B'].width=34
wb.save('/home/user/아이보리_노출추세_30일_20261223.xlsx')
