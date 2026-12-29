import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

def geometry(data,context):
    d=data.copy();c=context
    assert not d.duplicated(['period','retailer']).any()
    assert d.share_pct.between(0,100).all() and d.total_rmb_m.gt(0).all()
    assert d.groupby('period').total_rmb_m.nunique().eq(1).all() and set(d.period)==set(c['periods'])
    assert d.groupby('period').share_pct.sum().between(98,102).all()
    assert d.groupby('period').retailer.apply(lambda x: (x==c['other']).sum()==1).all()
    assert d.penetration_start_pct.isna().eq(d.penetration_end_pct.isna()).all()
    assert d[['penetration_start_pct','penetration_end_pct']].apply(lambda x:x.dropna().between(0,100).all()).all()
    d['x']=d.period.map({p:i for i,p in enumerate(c['periods'])});d['other']=d.retailer.eq(c['other'])
    d=d.sort_values(['x','other','share_pct'],ascending=[True,True,False],kind='stable')
    d['height']=100*d.share_pct/d.groupby('period').share_pct.transform('sum');d['bottom']=d.groupby('period').height.cumsum()-d.height;d['midpoint']=d.bottom+d.height/2
    d['amount_rmb_m_derived']=d.share_pct/100*d.total_rmb_m;d['amount_rmb_m_normalized_derived']=d.height/100*d.total_rmb_m;d['penetration_change_pp']=d.penetration_end_pct-d.penetration_start_pct
    return d

def render(data,theme,context):
    d=geometry(data,context);t=theme;c=context
    fig,(ax,tab)=plt.subplots(1,2,figsize=c['figsize'],gridspec_kw={'width_ratios':[1.25,1]},facecolor=t['background']);fig.subplots_adjust(left=.06,right=.96,top=.72,bottom=.16,wspace=.06)
    for z in (ax,tab):
        z.set_ylim(0,100);z.set_yticks([])
        for s in z.spines.values():s.set_visible(False)
    for r in d.itertuples():
        col=t['colors'][r.retailer];ax.bar(r.x,r.height,bottom=r.bottom,width=.94,color=col);lum=np.dot(to_rgb(col),[.2126,.7152,.0722]);ax.text(r.x,r.midpoint,f'{r.retailer} ({r.share_pct:g}%)',ha='center',va='center',fontsize=8 if r.height<6 else 10,color='white' if lum<.56 else t['ink'])
    tot=d.groupby('x').total_rmb_m.first();last=int(tot.index[-1]);ax.set_xlim(-.5,last+.5);ax.set_xticks(tot.index,c['periods']);ax.tick_params(length=0,labelsize=10)
    for x,v in tot.items():ax.text(x,101,f'{v:,.0f}',ha='center',va='bottom',weight='bold',clip_on=False)
    cagr=(tot.iloc[-1]/tot.iloc[0])**(1/c['year_span'])-1;v=c['reported_cagr'] if c['growth_mode']=='reported' else cagr*100
    ax.annotate('',xy=(last,108),xytext=(0,108),arrowprops=dict(arrowstyle='->',color=t['ink']),annotation_clip=False);ax.text(last/2,112,f'CAGR: {v:.0f}%',ha='center',weight='bold',clip_on=False)
    tab.set_xlim(0,1);tab.set_xticks([])
    for r in d[d.x==last].dropna(subset=['penetration_start_pct','penetration_end_pct']).itertuples():
        y=r.midpoint;tab.scatter(.02,y,marker='s',color=t['colors'][r.retailer],s=65);tab.text(.06,y,r.retailer,va='center',fontsize=10);tab.text(.52,y,f'{r.penetration_start_pct:g}%',ha='center',va='center',fontsize=10);tab.text(.69,y,'→',ha='center',va='center',fontsize=10);tab.text(.87,y,f'{r.penetration_end_pct:g}%',ha='center',va='center',fontsize=10)
    fig.text(.06,.94,c['title'],fontsize=22,weight='bold',color=t['ink']);fig.text(.06,.86,c['subtitle'],fontsize=12,weight='bold',color=t['ink']);fig.text(.54,.86,c['right_title'],fontsize=11,weight='bold',color=t['ink'],wrap=True);fig.text(.54,.82,f'{c["periods"][0]} → {c["periods"][-1]}',fontsize=10,color=t['ink']);fig.text(.06,.05,c['note'],fontsize=9,color=t['ink'],wrap=True)
    return fig

def main():
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='neutral');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);p.add_argument('--geometry');a=p.parse_args();r=Path(__file__).parent;d=pd.read_csv(r/'data.csv');c=json.loads((r/'config.json').read_text());f=render(d,c['THEME'][a.theme],c['CONTEXT']);f.savefig(a.output,dpi=a.dpi);plt.close(f)
    if a.geometry:geometry(d,c['CONTEXT']).to_csv(a.geometry,index=False)
if __name__=='__main__':main()
