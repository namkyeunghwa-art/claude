import json,datetime as dt
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,matplotlib.dates as md,matplotlib.ticker as mt
from matplotlib import font_manager as fm
fp=[f for f in fm.findSystemFonts() if 'wqy-zenhei' in f.lower()];fm.fontManager.addfont(fp[0]);plt.rcParams['font.family']=fm.FontProperties(fname=fp[0]).get_name()
o=json.load(open('iv_yoy.json'))
iv={d:{'imp':o['ty'][d]['impCnt'],'pur':o['ty_pur'][d]['n']} for d in o['ty']}
D={'전국구고양이':json.load(open('multi_전국구고양이.json')),'동양유니폼':json.load(open('multi_동양유니폼.json')),'아이보리':iv}
mask=lambda s:s[0]+'*'*(len(s)-1)
fig,axs=plt.subplots(len(D),1,figsize=(12,4*len(D)),dpi=150)
summ=[]
for ax,(nm,d) in zip(axs,D.items()):
    ds=sorted(d);x=[dt.date.fromisoformat(k) for k in ds];im=[d[k]['imp'] for k in ds];pu=[d[k]['pur'] for k in ds]
    ax.bar(x,im,color='#9ecae1',label='노출');ax.set_ylim(0,max(im)*1.2)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p:f'{v:,.0f}'));ax.set_ylabel('노출')
    a2=ax.twinx();a2.plot(x,pu,color='#d94801',marker='o',ms=3,lw=2,label='구매건수');a2.set_ylim(0,max(pu)*1.3 if max(pu) else 1);a2.set_ylabel('구매건수')
    ax.set_title(f'{mask(nm)}  —  30일 노출 {sum(im):,} · 구매 {sum(pu):,}건',fontsize=13,weight='bold',loc='left')
    ax.xaxis.set_major_formatter(md.DateFormatter('%m/%d'));ax.grid(axis='y',alpha=.3)
    h1,l1=ax.get_legend_handles_labels();h2,l2=a2.get_legend_handles_labels();ax.legend(h1+h2,l1+l2,loc='upper left')
    summ.append((mask(nm),ds,im,pu))
fig.suptitle('최근 30일 노출량 · 구매건수 (2026-11-23 ~ 12-22, 구매완료 기준)',fontsize=14,weight='bold')
plt.tight_layout(rect=(0,0,1,0.98));p='/home/user/업체별_노출_구매건수_30일_20261223.png';plt.savefig(p);print(p)
import openpyxl
from openpyxl.styles import Font,PatternFill
wb=openpyxl.Workbook();s=wb.active;s.title='요약';s.append(['업체','30일 노출','30일 구매건수','일평균 노출','일평균 구매'])
for m,ds,im,pu in summ: s.append([m,sum(im),sum(pu),round(sum(im)/30),round(sum(pu)/30,1)])
for m,ds,im,pu in summ:
    w=wb.create_sheet(m.replace('*','＊'));w.append(['날짜','노출','구매건수'])
    for k in range(len(ds)): w.append([ds[k],im[k],pu[k]])
for w in wb.worksheets:
    for c in w[1]: c.font=Font(bold=True);c.fill=PatternFill('solid',fgColor='DDEBF7')
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=14
    for r in w.iter_rows(min_row=2):
        for c in r[1:]: c.number_format='#,##0.#'
wb.save('/home/user/업체별_노출_구매건수_30일_20261223.xlsx')
for m,ds,im,pu in summ: print(m,sum(im),sum(pu))
