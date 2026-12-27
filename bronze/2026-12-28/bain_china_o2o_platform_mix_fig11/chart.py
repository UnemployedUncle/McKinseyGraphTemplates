import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def calculate(data,order):
    totals=data.groupby('year').total_rmb_bn.first().sort_index();assert data.groupby('year').total_rmb_bn.nunique().eq(1).all()
    s=data.pivot(index='year',columns='platform',values='share_pct').reindex(index=totals.index,columns=order);assert not s.isna().any().any() and np.allclose(s.sum(axis=1),100,atol=1.1) and (s>=0).all().all()
    return totals,s,s.div(s.sum(axis=1),axis=0).multiply(totals,axis=0)

def render(data,theme,context):
    c,t=context,theme;order=c['platform_order'];totals,s,amount=calculate(data,order);n=len(totals);x=np.arange(n);fig,ax=plt.subplots(figsize=t['figsize']);fig.subplots_adjust(left=.06,right=.98,top=.76,bottom=.14);bottom=np.zeros(n);maxv=totals.max();ax.set_xlim(-.55,n+5.4);ax.set_ylim(0,maxv*1.19);ax.axis('off')
    fig.text(.06,.94,c['title'],fontsize=19,weight='bold');fig.text(.06,.875,c['subtitle'],fontsize=11)
    lastcols=amount.iloc[-1];midpoints={};growth=data.pivot(index='year',columns='platform',values='reported_growth_pct').reindex(index=totals.index,columns=order) if c['growth_mode']=='reported' else amount.pct_change(fill_method=None)*100
    for i,p in enumerate(order):
        h=amount[p].to_numpy();ax.bar(x,h,bottom=bottom,width=.87,color=t['colors'][i]);midpoints[p]=bottom[-1]+h[-1]/2
        for j,(y,v) in enumerate(zip(bottom+h/2,s[p])):ax.text(j,y,f'{v:g}%',ha='center',va='center',fontsize=10,color='white' if i else '#222222')
        bottom+=h
    for j,(yr,v) in enumerate(totals.items()):ax.text(j,v+maxv*.025,f'{v:g}',ha='center',fontsize=11,weight='bold');ax.text(j,-maxv*.025,f'YTD {str(yr)[-2:]}Q3',ha='center',va='top',fontsize=10,clip_on=False)
    ax.hlines(0,-.5,n-.5,color='#222222',lw=.9)
    colx=[n+1.65,n+2.95];recent=list(totals.index[-2:]);ax.text(n+.05,maxv*1.12,'Platform',weight='bold',fontsize=10);ax.text(n+4.0,maxv*1.12,'Leading players',weight='bold',fontsize=10)
    for xpos,yr in zip(colx,recent):ax.text(xpos,maxv*1.12,f'{yr-1}–{yr}\ngrowth',ha='center',fontsize=10,weight='bold');g=c['total_growth'].get(str(yr)) if c['growth_mode']=='reported' else totals.pct_change().loc[yr]*100;ax.text(xpos,maxv*1.05,f'{g:+.0f}%' if g is not None else '—',ha='center',fontsize=10,weight='bold')
    for i,p in enumerate(order):
        y=midpoints[p];ax.scatter(n-.18,y,marker='s',s=75,color=t['colors'][i]);ax.text(n+.05,y,p.replace('Retailer self-run apps','Retailer\nself-run apps').replace('Other digital platform','Other digital\nplatform'),va='center',fontsize=10)
        for xpos,yr in zip(colx,recent):v=growth.loc[yr,p];ax.text(xpos,y,f'{v:+.0f}%' if pd.notna(v) else '—',ha='center',va='center',fontsize=10)
        ax.text(n+4.0,y,c['players'].get(p,'').replace('; ','\n'),va='center',fontsize=9)
    fig.text(.06,.035,'Source: Worldpanel by Numerator; Bain analysis | Amounts derived from rounded published totals and shares.',fontsize=9,color='#555555');return fig

if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='neutral');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);a=p.parse_args()
    root=Path(__file__).resolve().parent;cfg=json.loads((root/'config.json').read_text());fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']);fig.savefig(a.output,dpi=a.dpi);plt.close(fig)
