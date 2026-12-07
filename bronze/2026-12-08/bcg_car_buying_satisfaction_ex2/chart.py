import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def render(data, theme, context):
    c=context; t=theme; d=data.copy(); d['value']=pd.to_numeric(d['value'],errors='raise')
    if d[['category','series']].duplicated().any() or not np.isfinite(d.value).all():
        raise ValueError('Duplicate or nonfinite values')
    p=d.pivot(index='category',columns='series',values='value').reindex(index=c['categories'],columns=c['series'])
    if p.isna().any().any() or p.shape[0]!=len(d.category.unique()) or p.shape[1]!=len(d.series.unique()):
        raise ValueError('Incomplete grid or unexpected category/series')
    fig,ax=plt.subplots(figsize=t['figsize']); fig.subplots_adjust(**t['margins'])
    fig.patch.set_facecolor(t['background']); ax.set_facecolor(t['background']); x=np.arange(len(p)); colors=t['colors']; fg=t['foreground']
    if c['kind']=='stacked':
        if (p<0).any().any() or not np.allclose(p.sum(axis=1),100,atol=1): raise ValueError('Invalid composition')
        bottom=np.zeros(len(p))
        for j,s in enumerate(c['series']):
            bars=ax.bar(x,p[s],bottom=bottom,width=t['bar_width'],color=colors[j],label=s)
            ax.bar_label(bars,labels=[f'{v:g}' for v in p[s]],label_type='center',fontsize=11,color=t['label_colors'][j]); bottom+=p[s].to_numpy()
        for i,v in enumerate(p[c['net_positive']]-p[c['net_negative']]): ax.text(i,bottom[i]+7,f'{v:+g}',ha='center',color=fg,fontsize=11)
        ax.text(.005,.79,'Net increase (pp)',transform=ax.transAxes,ha='left',fontsize=8,color=fg)
        ax.set_ylim(0,150); ax.set_yticks([])
        if c.get('overall_note'): ax.text(.5, .94,c['overall_note'],transform=ax.transAxes,ha='center',fontsize=13,color=fg,weight='bold')
        ax.legend(ncol=3,loc='lower left',bbox_to_anchor=(0,1.01),frameon=False)
    elif c['kind']=='grouped':
        if (p<0).any().any() or (p>100).any().any(): raise ValueError('Percent out of range')
        w=t['bar_width']; a,b=c['series']
        for j,s in enumerate(c['series']):
            bars=ax.bar(x+(j-.5)*w,p[s],width=w,color=colors[j],label=s)
            ax.bar_label(bars,labels=[f'{v:.1f}' for v in p[s]],padding=2,fontsize=9,color=fg,weight='bold')
        for i,(v1,v2) in enumerate(zip(p[a],p[b])):
            y=max(v1,v2)+15; ax.plot([i-w/2,i-w/2,i+w/2,i+w/2],[v1+6,y,y,v2+6],lw=.8,color=fg)
            ax.text(i,y+2,f'{v1-v2:+.1f}pp',ha='center',fontsize=9,color=fg)
        ax.set_ylim(0,max(115,float(p.max().max())+24)); ax.set_yticks(np.arange(0,101,20)); ax.legend(loc='upper center',bbox_to_anchor=(.5,-.15),ncol=2,frameon=False)
    elif c['kind']=='line':
        xx=np.array([int(v) for v in p.index]); ax.set_xlim(xx.min()-.25,xx.max()+1.9)
        for i,(lo,hi,label) in enumerate(c['bands']):
            ax.axvspan(lo,hi,color=t['bands'][i],zorder=0); ax.text(lo+.12,19.1,label,va='top',fontsize=9,color=fg)
        for j,s in enumerate(c['series']):
            ax.plot(xx,p[s],color=colors[j],marker='o',ms=3.5,lw=1.8,label=s)
            ax.annotate(s,(xx[-1],p[s].iloc[-1]),xytext=(7,c['label_offsets'][j]),textcoords='offset points',va='center',fontsize=10,weight='bold',color=fg)
        ax.set_ylim(-5.2,20.5); ax.set_yticks(np.arange(-5,21,5)); ax.set_xticks(xx[::5]); ax.grid(axis='y',alpha=.15); ax.axhline(0,color=fg,lw=.7)
    else: raise ValueError('Unknown kind')
    if c['kind']!='line': ax.set_xticks(x,c['categories']); ax.tick_params(axis='x',length=0,labelsize=10)
    ax.tick_params(colors=fg); ax.spines[['top','right','left']].set_visible(False); ax.spines['bottom'].set_color(fg); ax.tick_params(axis='y',length=0)
    if c['kind']=='line': ax.spines['bottom'].set_visible(False)
    fig.text(.06,.95,c['title'],fontsize=17,weight='bold',color=fg,va='top')
    fig.text(.06,.89,c['subtitle'],fontsize=10,color=fg,va='top')
    fig.text(.06,.035,c['footnote'],fontsize=8,color=fg,va='bottom',wrap=True)
    return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); args=p.parse_args(); root=Path(__file__).parent
    cfg=json.loads((root/'config.json').read_text()); d=pd.read_csv(root/'data.csv',dtype={'category':str}); f=render(d,cfg['THEME'][args.theme],cfg['CONTEXT']); f.savefig(args.output,dpi=args.dpi); plt.close(f)
if __name__=='__main__': main()
