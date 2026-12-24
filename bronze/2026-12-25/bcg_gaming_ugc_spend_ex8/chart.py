import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def render(data, theme, context):
    c=context; t=theme
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':t['font_size'],'axes.spines.top':False,'axes.spines.right':False})
    d=data.reset_index(drop=True); n=len(d); y=np.arange(n)
    fig=plt.figure(figsize=c['figsize'],facecolor='white')
    if c['type']=='signed_panels':
        gs=fig.add_gridspec(1,4,left=.31,right=.97,bottom=.13,top=.79,wspace=.12,width_ratios=[1,1,1,1]); axes=[fig.add_subplot(gs[0,i]) for i in range(4)]
        for i,(ax,col) in enumerate(zip(axes,c['columns'])):
            v=d[col].to_numpy(); colors=[t['accent'] if i and abs(a)>=c['highlight_threshold'] else t['base'] for a in v]
            ax.barh(y,v,height=.58,color=colors,zorder=2); ax.axvline(0,color=t['ink'],lw=.8,zorder=3)
            ax.set_xlim(c['limits'][i]); ax.set_ylim(n-.5,-.5); ax.set_xticks([]); ax.set_yticks(y,labels=d['category'] if i==0 else ['']*n); ax.tick_params(axis='y',length=0,pad=8); ax.set_title(c['labels'][i],loc='center',pad=10)
            for spine in ax.spines.values(): spine.set_visible(False)
            for j,a in enumerate(v):
                ax.text(a/2 if abs(a)>=2 else a+(.5 if a>=0 else -.5),j,f'{a:g}',ha='center',va='center',fontsize=t['font_size']-1,zorder=4)
                if j<n-1: ax.axhline(j+.5,color=t['grid'],lw=.6,zorder=1)
        fig.text(.64,.86,c['annotation'],ha='center',fontsize=10,color=t['ink'])
    elif c['type']=='distribution':
        ax=fig.add_axes([.07,.22,.64,.56]); v=d['value'].to_numpy(); x=np.arange(n)
        bars=ax.bar(x,v,color=t['accent'],width=.78); ax.bar_label(bars,fmt='%g',padding=3,fontsize=t['font_size']-1)
        ax.set_ylim(0,c['ymax']); ax.set_xticks(x,d['category']); ax.tick_params(axis='x',length=0); ax.set_yticks([]); ax.spines[['left','bottom']].set_visible(False); ax.set_xlabel(c['xlabel'],labelpad=10)
        fig.text(.75,.68,c['annotation'],va='top',ha='left',fontsize=t['font_size']-1,linespacing=1.6,bbox={'boxstyle':'round,pad=.8','facecolor':t['panel'],'edgecolor':'none'})
    elif c['type']=='dumbbell':
        ax=fig.add_axes([.31,.14,.65,.61]); a=d['prior'].to_numpy(); b=d['current'].to_numpy(); ax.hlines(y,a,b,color=t['base'],lw=1.2,zorder=2); ax.scatter(a,y,c=t['base'],s=45,zorder=3,label=c['labels'][0]); ax.scatter(b,y,c=t['accent'],s=75,zorder=4,label=c['labels'][1]); ax.set_yticks(y,d['category']); ax.set_ylim(n-.5,-.5); ax.set_xlim(c['limits']); ticks=np.arange(c['limits'][0],c['limits'][1]+1,c['tick_step']); ax.set_xticks(ticks,[f'{x:g}%' for x in ticks]); ax.grid(axis='x',color=t['grid'],lw=.7); ax.grid(axis='y',color=t['grid'],lw=.45); ax.spines['left'].set_visible(False); ax.tick_params(axis='both',length=0); ax.legend(loc='lower left',bbox_to_anchor=(-.46,1.09),ncol=2,frameon=False,handletextpad=.3,columnspacing=.8)
    else: raise ValueError(c['type'])
    fig.text(.04,.965,c['title'],ha='left',va='top',fontsize=t['title_size'],fontweight='bold',color=t['ink']); fig.text(.04,.90,c['subtitle'],ha='left',va='top',fontsize=t['font_size'],color=t['ink']); fig.text(.04,.035,c['footnote'],fontsize=8,color='#555555',va='bottom'); return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='neutral'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); args=p.parse_args(); root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][args.theme],cfg['CONTEXT']); fig.savefig(args.output,dpi=args.dpi); plt.close(fig)
if __name__=='__main__': main()
