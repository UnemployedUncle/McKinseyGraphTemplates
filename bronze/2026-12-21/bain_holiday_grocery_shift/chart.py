import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def render(data,theme,context):
    d=data.reset_index(drop=True).copy(); t=theme; c=context; colors=t['colors']; kind=c['kind']
    fig=plt.figure(figsize=c['figsize'],facecolor='white'); fig.text(.02,.96,c['title'],fontsize=t['title_size'],weight='bold',va='top')
    if kind=='stack_range':
        ax=fig.add_axes(c['axes'][0]); x=np.arange(len(d))*2; b=(d.fashion_low+d.fashion_high)/2; a=(d.luxury_low+d.luxury_high)/2
        ax.bar(x,b,width=.9,color=colors[0]); ax.bar(x,a,bottom=b,width=.9,color=colors[1]);
        def fmt(lo,hi): return f'{lo:g}' if lo==hi else f'{lo:g}–{hi:g}'
        for i,row in d.iterrows():
            ax.text(x[i],b.iloc[i]/2,fmt(row.fashion_low,row.fashion_high),ha='center',va='center',color='white',fontsize=11)
            ax.text(x[i],b.iloc[i]+a.iloc[i]/2,fmt(row.luxury_low,row.luxury_high),ha='center',va='center',fontsize=11)
            ax.text(x[i],b.iloc[i]+a.iloc[i]+2,fmt(row.total_low,row.total_high),ha='center',fontsize=11)
            if i:
                for j,series in enumerate(['fashion','luxury']):
                    lo=row[series+'_delta_low']; hi=row[series+'_delta_high']; label=f'{lo:+g}' if lo==hi else (f'{hi:+g} to\n{lo:+g}' if hi<0 else f'{lo:+g} to\n{hi:+g}')
                    ypos=(b.iloc[i-1]/2+b.iloc[i]/2)/2 if j==0 else (b.iloc[i-1]+a.iloc[i-1]/2+b.iloc[i]+a.iloc[i]/2)/2
                    ax.scatter(x[i]-1,ypos,s=1050,c=colors[2],edgecolors='none'); ax.text(x[i]-1,ypos,label,ha='center',va='center',fontsize=9)
        ax.set(xticks=x,xticklabels=d.category.str.replace(' average','\naverage'),ylim=(0,max(d.total_high)*1.12),xlim=(-.55,x[-1]+.55)); ax.set_yticks([]); ax.axhline(0,color='#444444',lw=.8)
        for j,label in enumerate(c['legend'][:2]): ax.text(-.12,.30 if j==0 else .78,label,transform=ax.transAxes,color=colors[j],ha='right',weight='bold')
        fig.text(.02,.85,'●  '+c['legend'][2],color='#666666',fontsize=10)
    elif kind=='dot_bar':
        ax=fig.add_axes(c['axes'][0]); ax2=fig.add_axes(c['axes'][1]); y=np.arange(len(d)); ax.invert_yaxis(); ax2.invert_yaxis()
        for i,row in d.iterrows():
            ax.hlines(i,0,100,color='#dddddd',lw=.7); ax.scatter([row.fewer,row.more],[i,i],c=colors[:2],s=24,zorder=3)
            for val in [row.fewer,row.more]: ax.text(val+2.5,i,f'{val:g}',va='center',fontsize=8)
            ax2.barh(i,row.gap,color=colors[2],height=.58); ax2.text(row.gap+.5,i,f'{row.gap:g}',va='center',fontsize=8)
        ax.set(xlim=(0,100),yticks=y,yticklabels=d.category,xticks=[0,50,100]); ax.xaxis.tick_top(); ax2.set(xlim=(0,max(d.gap)*1.13),yticks=y); ax2.set_yticklabels([]); ax2.set_xticks([])
        ax.set_title(c['panel_titles'][0],fontsize=10,loc='left',pad=12); ax2.set_title(c['panel_titles'][1],fontsize=10,loc='left',pad=12)
        fig.legend(handles=[plt.Line2D([],[],marker='o',ls='',color=colors[i],label=c['legend'][i]) for i in [1,0]],loc='lower center',bbox_to_anchor=(.47,.065),frameon=False,fontsize=9)
        for s in ax2.spines.values(): s.set_visible(False)
        ax2.tick_params(length=0)
    else:
        ax=fig.add_axes(c['axes'][0]); x=np.arange(len(d)); width=.24
        for j,col in enumerate(c['series']):
            bars=ax.bar(x+(j-1)*width,d[col],width=width*.88,color=colors[j],label=c['legend'][j]); ax.bar_label(bars,fmt='%+.1f',padding=3,fontsize=10)
        ax.set(xticks=x,xticklabels=d.category,ylim=(0,max(d[c['series']].max())*1.13)); ax.set_yticks([]); ax.axhline(0,color='#666666',lw=.8)
        fig.legend(*ax.get_legend_handles_labels(),loc='upper left',bbox_to_anchor=(.02,.89),ncol=3,frameon=False,fontsize=10)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,labelsize=9); fig.text(.02,.025,c['note'],fontsize=8,color='#666666',va='bottom'); return fig

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args(); root=Path(__file__).parent
    cfg=json.loads((root/'config.json').read_text()); fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
