import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def render(data, theme, context):
    c,t=context,theme
    fig,ax=plt.subplots(figsize=c['size']); fig.subplots_adjust(**c['layout'])
    fig.patch.set_facecolor('white'); ax.spines[['top','right','left']].set_visible(False)
    fig.text(.03,.95,c['title'],fontsize=16,weight='bold',va='top',color=t['ink'])
    fig.text(.03,.035,c['note'],fontsize=8,color='#666666')
    colors=t['colors']; typ=c['type']
    if typ=='margin':
        p=data.pivot(index='category',columns='metric',values='value').loc[c['categories']]
        y=np.arange(len(p)); h=.17
        for j,m in enumerate(c['series']):
            a=ax.barh(y+(j-1)*h,p[m],height=h,color=colors[j],label=m)
            ax.bar_label(a,fmt='%.1f',padding=3,fontsize=10)
        ax.scatter(np.full(len(y),-4.7),y,s=p['share']*44,color=colors[2],clip_on=False)
        for i,v in enumerate(p['share']):
            ax.text(-4.7 if v>=10 else -4.1,i,f'{v:g}%',ha='center' if v>=10 else 'left',va='center',color='white' if v>=10 else t['ink'],fontsize=10)
        for i,v in enumerate(p['change']):
            ax.scatter(30,i,s=650,color=colors[0]); ax.text(30,i,f'{v:+.1f}',ha='center',va='center',fontsize=10)
        for i in y[:-1]: ax.axhline(i+.5,color='#cccccc',lw=.7)
        b=float(p['benchmark'].dropna().iloc[0]); ax.axvline(b,color='#bfc2c4',ls='--'); ax.axvline(0,color=t['ink'],lw=.7)
        ax.text(b+.3,len(y)-.17,f'{b:.1f}% industry average',fontsize=10,color=colors[2],va='center')
        ax.set(yticks=y,yticklabels=p.index,xlim=(-8,33),ylim=(len(y)-.05,-.65),xticks=[]); ax.spines['bottom'].set_visible(False)
        ax.tick_params(axis='y',length=0,pad=5); ax.legend(loc='lower center',bbox_to_anchor=(.49,1.01),ncol=3,frameon=False)
        if c.get('annotation'):
            a=c['annotation']; ax.text(a['x'],list(p.index).index(a['category']),a['text'],fontsize=9,color='#888888',va='center')
        ax.text(-4.7,-.85,c['left_header'],ha='center',va='bottom',fontsize=9); ax.text(30,-.85,c['right_header'],ha='center',va='bottom',fontsize=9)
    elif typ=='gap':
        p=data.pivot(index='category',columns='metric',values='value').loc[c['categories']]; x=np.arange(len(p))
        for j,m in enumerate(c['series']): ax.plot(x,p[m],'-o',lw=1.7,ms=3.5,color=colors[j],label=m)
        for i,g in enumerate(p['gap']):
            ax.text(i,1.13,f'{g:,.0f}',transform=ax.get_xaxis_transform(),ha='center',va='center',fontsize=8,color=t['ink'],bbox=dict(boxstyle='round,pad=.22',facecolor=colors[2 if g>=0 else 3],edgecolor='none'))
        ax.text(0,1.22,c['gap_header'],transform=ax.transAxes,fontsize=10,weight='bold')
        ax.set(xticks=x,xticklabels=p.index,ylim=(0,c['ymax']),xlim=(-.5,len(x)-.5)); ax.tick_params(axis='x',labelsize=8,length=0)
        ax.set_yticks(np.linspace(0,c['ymax'],4)); ax.set_ylabel(c['unit']); ax.legend(loc='upper center',bbox_to_anchor=(.5,-.13),ncol=2,frameon=False); ax.grid(axis='y',alpha=.15)
        start,end=c['forecast_start'],len(x)-1
        ax.plot([start,start,end,end],[-.08,-.1,-.1,-.08],transform=ax.get_xaxis_transform(),color='#777777',lw=.8,clip_on=False)
        ax.text((start+end)/2,-.12,c['forecast_label'],transform=ax.get_xaxis_transform(),fontsize=9,color='#666666',ha='center',va='top')
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.20),ncol=2,frameon=False)
    elif typ=='stack':
        p=data.pivot(index=['category','period'],columns='metric',values='value').reindex(pd.MultiIndex.from_product([c['categories'],c['periods']]))
        x=np.array([i*(len(c['periods'])+1)+j for i in range(len(c['categories'])) for j in range(len(c['periods']))]); base=np.zeros(len(p))
        for j,m in enumerate(c['series']):
            v=p[m].to_numpy(); ax.bar(x,v,bottom=base,width=.8,color=colors[j],edgecolor='white',linewidth=.5,label=m); base+=v
        for i,v in enumerate(p['total']): ax.text(x[i],v+max(p['total'])*.018,f'{v:,.0f}',ha='center',weight='bold',fontsize=10)
        ax.set(xticks=x,xticklabels=[str(v) for v in p.index.get_level_values(1)],ylim=(0,max(p['total'])*1.13),yticks=[]); ax.tick_params(axis='x',length=0)
        for i,g in enumerate(c['categories']): ax.text(i*(len(c['periods'])+1)+(len(c['periods'])-1)/2,-.13,g,transform=ax.get_xaxis_transform(),ha='center',va='top',fontsize=10,weight='bold')
        ax.legend(loc='lower left',bbox_to_anchor=(0,1.02),ncol=3,frameon=False,fontsize=9)
    else: raise ValueError(typ)
    return fig

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']); Path(a.output).parent.mkdir(parents=True,exist_ok=True); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
