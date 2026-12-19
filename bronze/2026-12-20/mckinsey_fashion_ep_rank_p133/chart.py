import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd
import numpy as np

def render(data, theme, context):
    c=context; t=theme; d=data.copy(); kind=c['kind']
    fig=plt.figure(figsize=c['figsize'],facecolor='white')
    fig.text(.04,.96,c['title'],fontsize=15,weight='bold',va='top')
    fig.text(.04,.90,c['subtitle'],fontsize=10,va='top',color='#555555')
    if kind=='rank':
        ax=fig.add_axes([.28,.10,.54,.72]); y=np.arange(len(d)); v=d.value.to_numpy(); new=d.new_entrant.astype(bool)
        ax.barh(y,v,color=[t['colors'][1] if n else t['colors'][0] for n in new],height=.72)
        ax.set(yticks=y,yticklabels=d.category,xlim=(0,max(v)*1.16)); ax.invert_yaxis(); ax.set_xticks([])
        for i,(val,delta) in enumerate(zip(v,d.rank_change)):
            ax.text(val+max(v)*.012,i,f'{val:,.0f}',va='center',fontsize=9)
            ax.text(1.04,i,f'{delta:+d}' if delta else 'Unchanged',transform=ax.get_yaxis_transform(),va='center',fontsize=9,color=t['positive'] if delta>0 else t['negative'] if delta<0 else '#333333')
        ax.text(1.04,1.035,c['rank_header'],transform=ax.transAxes,fontsize=9,va='bottom')
        fig.legend(handles=[Patch(color=t['colors'][1],label=c['legend'][0])],loc='upper left',bbox_to_anchor=(.04,.865),frameon=False,fontsize=9)
    elif kind=='dumbbell':
        ax=fig.add_axes([.23,.16,.72,.64]); y=np.arange(len(d))+d.group_offset.to_numpy(); a=d.delegate.to_numpy(); b=d.recommend.to_numpy()
        for i,(p,q) in enumerate(zip(a,b)):
            ax.hlines(y[i],0,100,color='#dedede',lw=.8); ax.hlines(y[i],p,q,color=t['colors'][0],lw=1.5)
            ax.scatter([p,q],[y[i],y[i]],s=48,c=t['colors'][:2],zorder=3)
            ax.text(p-2,y[i],str(p),ha='right',va='center',fontsize=9); ax.text(q+2,y[i],str(q),ha='left',va='center',fontsize=9)
        ax.set(yticks=y,yticklabels=d.category,xlim=(0,100)); ax.invert_yaxis();
        ax.get_yticklabels()[0].set_weight('bold'); ax.set_xticks([0,25,50,75,100]); ax.xaxis.tick_top()
        for g,grp in d.groupby('group',sort=False):
            if g!='All': ax.text(-.30,y[grp.index[0]]-.65,g,transform=ax.get_yaxis_transform(),fontsize=9,weight='bold',va='center',clip_on=False)
        fig.legend(handles=[plt.Line2D([0],[0],marker='o',ls='',color=t['colors'][1],label=c['legend'][0]),plt.Line2D([0],[0],marker='o',ls='',color=t['colors'][0],label=c['legend'][1])],loc='lower center',bbox_to_anchor=(.5,.065),frameon=False,ncol=2,fontsize=8)
    else:
        ax=fig.add_axes([.06,.13,.66,.66]); y=np.arange(len(d)); bottom=np.zeros(len(d)); cols=c['series']
        for k,col in enumerate(cols):
            a=d[col].to_numpy(); ax.bar(y,a,bottom=bottom,color=t['colors'][k],width=.82,label=c['legend'][k],edgecolor='white',lw=.3); bottom+=a
        for i,v in enumerate(d.total): ax.text(i,v+.08,f'{v:g}',ha='center',va='bottom',fontsize=8,weight='bold')
        ticks=list(range(0,len(d),3)); ticks=ticks[:-1]+[len(d)-1] if ticks[-1]!=len(d)-1 else ticks; ax.set(xticks=ticks,xticklabels=d.category.iloc[ticks],ylim=(0,max(d.total)*1.14)); ax.set_yticks([]); ax.axhline(0,color='#555555',lw=.8)
        fig.legend(*ax.get_legend_handles_labels(),loc='upper left',bbox_to_anchor=(.04,.85),ncol=3,fontsize=8,frameon=False)
        fig.text(.75,.79,c['side_title'],fontsize=10,va='top')
        for i,(label,val) in enumerate(c['side']):
            fig.text(.75,.65-i*.13,label,fontsize=9,va='top'); fig.text(.75,.615-i*.13,val,fontsize=15,weight='bold',va='top')
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,labelsize=9)
    fig.text(.04,.025,c['note'],fontsize=8,color='#666666',va='bottom')
    return fig

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args(); root=Path(__file__).parent
    cfg=json.loads((root/'config.json').read_text()); fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
