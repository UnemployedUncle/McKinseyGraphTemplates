import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

def geometry(data,context):
    d=data.copy();c=context
    assert not d.duplicated(['region','year']).any()
    assert d[['offense_pct','defense_pct']].apply(lambda x:x.between(0,100)).all().all()
    d['gap_derived_pp']=d.defense_pct-d.offense_pct
    d['x']=d.gap_reported_pp if c['gap_mode']=='reported' else d.gap_derived_pp
    d['y']=d.region.map({r:i for i,r in enumerate(c['regions'])})
    assert d.y.notna().all() and d.x.between(*c['xlim']).all()
    assert all(set(g.year)==set(c['years']) for _,g in d.groupby('region'))
    assert set(d.region)==set(c['regions']) and len(c['years'])==2
    close=d.groupby('region').x.transform(lambda x: x.max()-x.min()<10)
    d['plot_y']=d.y+np.where(close,np.where(d.year.eq(c['years'][0]),-.16,.16),0)
    return d

def render(data,theme,context):
    d=geometry(data,context);t=theme;c=context
    fig,ax=plt.subplots(figsize=c['figsize'],facecolor=t['background']);fig.subplots_adjust(left=.20,right=.96,bottom=.20,top=.72)
    cmap=LinearSegmentedColormap.from_list('gap',[t['left'],t['mid'],t['right']]);lo,hi=c['xlim'];years=c['years']
    for i,r in enumerate(c['regions']):
        g=d[d.region==r].set_index('year');x0,x1=g.loc[years,'x'];y0,y1=g.loc[years,'plot_y'];off=abs(y1-y0)
        ax.imshow(np.linspace(0,1,400)[None,:],extent=(lo,hi,i-.43,i+.43),cmap=cmap,aspect='auto',zorder=0)
        ax.annotate('',xy=(x1,y1),xytext=(x0,y0),arrowprops=dict(arrowstyle='->',color=t['start'],shrinkA=14,shrinkB=14),zorder=2)
        for x,y,col in [(x0,y0,t['start']),(x1,y1,t['end'])]:
            ax.scatter(x,y,s=650 if not off else 480,color=col,zorder=3);ax.text(x,y,f'{x:+g}',ha='center',va='center',color='white',weight='bold',fontsize=10,zorder=4)
    ax.axvline(0,color='#737373',lw=1);ax.set(xlim=(lo,hi),ylim=(len(c['regions'])-.5,-.5),yticks=range(len(c['regions'])),yticklabels=c['regions'],xticks=[lo,0,hi]);ax.xaxis.tick_top();ax.set_xticklabels([str(lo),'0',f'+{hi}']);ax.tick_params(length=0,labelsize=11,colors=t['ink']);ax.tick_params(axis='y',pad=12)
    for s in ax.spines.values():s.set_visible(False)
    ax.text(0,1.09,'Offense',transform=ax.transAxes,ha='left',weight='bold',color=t['ink']);ax.text(1,1.09,'Defense',transform=ax.transAxes,ha='right',weight='bold',color=t['ink']);ax.text(.5,1.09,'Parity',transform=ax.transAxes,ha='center',weight='bold',color=t['ink'])
    fig.text(.04,.94,c['title'],fontsize=25,weight='bold',color=t['ink']);fig.text(.04,.87,c['subtitle'],fontsize=14,color=t['ink'])
    handles=[plt.Line2D([],[],marker='o',linestyle='none',color=col,label=str(y),markersize=9) for y,col in zip(years,[t['start'],t['end']])];ax.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,-.04),ncol=2,frameon=False)
    fig.text(.04,.095,c['left_label']+' | '+c['right_label'],fontsize=9,color=t['ink']);fig.text(.04,.055,c['note'],fontsize=9,color=t['ink'],wrap=True)
    return fig

def main():
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='neutral');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);p.add_argument('--geometry');a=p.parse_args();r=Path(__file__).parent;d=pd.read_csv(r/'data.csv');c=json.loads((r/'config.json').read_text());f=render(d,c['THEME'][a.theme],c['CONTEXT']);f.savefig(a.output,dpi=a.dpi);plt.close(f)
    if a.geometry:geometry(d,c['CONTEXT']).to_csv(a.geometry,index=False)
if __name__=='__main__':main()
