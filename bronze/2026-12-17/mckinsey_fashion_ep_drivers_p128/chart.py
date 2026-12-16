import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Patch
import numpy as np
import pandas as pd


def render(data, theme, context):
    t,c=theme,context
    fig,ax=plt.subplots(figsize=c['figsize']); fig.patch.set_facecolor(t['background']); ax.set_facecolor(t['background'])
    fig.subplots_adjust(**c['margins']); fig.text(c['margins']['left'],.94,c['title'],fontsize=c['title_size'],color=t['text'],ha='left',va='top',fontweight='bold')
    ax.spines[:].set_visible(False); ax.tick_params(length=0, colors=t['text']); ax.tick_params(axis='both',labelsize=10)
    kind=c['kind']; cats=c['categories']; palette=t['palette']
    def values(metric):
        return data[data.metric==metric].set_index('category').loc[cats,'value'].to_numpy(float)
    if kind=='matrix':
        ax.set_xlim(-1.6,5.2); ax.set_ylim(len(cats)-.5,-1.5); ax.axis('off')
        shares=values('revenue_share'); metrics=c['metrics']; labels=c['metric_labels']
        for j,label in enumerate(labels): ax.text(j+.85,-.82,label,ha='center',va='center',fontsize=10,color=t['text'])
        for i,cat in enumerate(cats):
            ax.axhline(i+.5,color=t['line'],lw=.8); ax.text(-.65,i,cat,va='center',fontsize=11,color=t['text'])
            ax.scatter([.85],[i],s=shares[i]*c['bubble_scale'],color=palette[0],zorder=3)
            ax.text(.85+(.18 if shares[i]<c['small_bubble_threshold'] else 0),i,f'{shares[i]:g}%',ha='left' if shares[i]<c['small_bubble_threshold'] else 'center',va='center',color=t['text'] if shares[i]<c['small_bubble_threshold'] else 'white',fontsize=10,zorder=4)
            for k,metric in enumerate(metrics):
                v=values(metric)[i]; j=k+1; favorable=v*c['impact_sign'][k] if k<3 else v
                if k<3 and v!=0:
                    color=palette[1] if favorable<0 else (palette[3] if abs(v)>=c['strong_threshold'][k] else palette[5] if k==0 else palette[2])
                    ax.add_patch(Rectangle((j+.85-.47,i-.27),.94,.54,facecolor=color,edgecolor='none'))
                suffix=c['suffixes'][k]; fmt=f'{v:+.1f}' if k<3 else f'{v:+.0f}'
                if v==0: fmt='0.0' if k<3 else '0'
                ax.text(j+.85,i,fmt+suffix,ha='center',va='center',fontsize=11,color=t['text'])
        for group in c['groups']:
            start,end=group['start'],group['end']; ax.add_patch(Rectangle((-1.55,start-.49),.43,end-start+1-.02,facecolor=palette[4],edgecolor='none')); ax.text(-1.335,(start+end)/2,group['label'],rotation=90,va='center',ha='center',fontsize=11,fontweight='bold')
        ax.legend(handles=[Patch(facecolor=palette[2],label=c['legend'][0]),Patch(facecolor=palette[1],label=c['legend'][1])],loc='upper left',bbox_to_anchor=(0,1.10),frameon=False,ncol=2,fontsize=9)
    elif kind=='paired_funnel':
        ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(-.6,3.6)
        for i,cat in enumerate(cats): ax.text(0,2-i,cat,fontsize=10,va='center',color=t['text'])
        for j,market in enumerate(c['markets']):
            x=c['panel_x'][j]; ax.text(x,3.17,market,fontsize=11,fontweight='bold',color=t['text']); ax.text(x,2.77,c['market_notes'][j],fontsize=8,color=t['text'])
            vals=values(market)
            for i,v in enumerate(vals):
                y=2-i; w=v*c['bar_scale']; ax.add_patch(Rectangle((x,y-.22),w,.44,color=palette[0])); ax.text(x+w+1,y,f'{v:g}',va='center',fontsize=11,fontweight='bold',color=t['text'])
                if i<len(vals)-1:
                    rate=vals[i+1]/v*100 if v else None; ax.text(x,y-.43,('↓ '+f'{rate:.0f}% '+c['ratio_labels'][i]) if rate is not None else 'N/A',fontsize=9,color=t['muted'],va='center')
        ax.plot([c['divider_x']]*2,[-.35,3.35],ls=':',color=t['line'])
    elif kind=='grouped_stack':
        n=len(cats); years=c['years']; width=c['bar_width']; x=np.arange(n)*c['group_spacing']
        for j,year in enumerate(years):
            d=data[data.period.astype(str)==str(year)]; total=d[d.metric=='total'].set_index('category').loc[cats,'value'].to_numpy(float); mega=d[d.metric=='megadeal'].set_index('category').loc[cats,'value'].to_numpy(float)
            if np.any(mega<0) or np.any(mega>total): raise ValueError('Invalid stacked components')
            pos=x+(j-(len(years)-1)/2)*width; ax.bar(pos,total-mega,width*.88,color=palette[j]); ax.bar(pos,mega,width*.88,bottom=total-mega,color=palette[len(years)])
            for xx,v in zip(pos,total): ax.text(xx,v+max(total)*.025,f'{v:,.0f}',ha='center',va='bottom',fontsize=9,fontweight='bold',color=t['text'])
        ax.set_ylim(0,data.loc[data.metric=='total','value'].max()*1.16); ax.set_xticks(x,cats); ax.set_yticks([]); ax.axhline(0,color=t['line'],lw=1); ax.legend(handles=[Patch(color=palette[j],label=str(y)) for j,y in enumerate(years)]+[Patch(color=palette[len(years)],label=c['legend'])],loc='upper left',bbox_to_anchor=(0,1.11),ncol=4,frameon=False,fontsize=10)
    else: raise ValueError(kind)
    fig.text(c['margins']['left'],.025,c['footnote'],fontsize=8,color=t['muted'],va='bottom'); return fig

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',default='source.png'); p.add_argument('--dpi',type=int,default=200); a=p.parse_args(); root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
