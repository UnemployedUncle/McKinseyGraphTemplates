from pathlib import Path
import argparse,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.patches import Patch

def render(data, theme, context):
    c=context; t=theme; d=data.copy(); kind=c['kind']
    if d['value'].isna().any() or (d.value<0).any() or not d.provenance.eq('reported').all():
        raise ValueError('Expected nonnegative reported values')
    if d.duplicated(['panel','metric','series']).any(): raise ValueError('Duplicate observation')
    if kind=='rank_grid' and (d.value>100).any(): raise ValueError('Percent must be in [0,100]')
    fig=plt.figure(figsize=c['figsize'],facecolor=t['background'])
    fig.text(.04,.96,c['title'],fontsize=c['title_size'],weight='bold',va='top',color=t['text'])
    fig.text(.04,.91,c['subtitle'],fontsize=10,va='top',color=t['text'])
    if kind=='bubble':
        ax=fig.add_axes(c['rect']); ax.set_xlim(0,1); ax.set_ylim(-.85,len(d.panel.unique())-.3); ax.invert_yaxis(); ax.axis('off')
        groups=list(d.panel.unique()); positions=c['positions']; series=c['series']
        for x,s in zip(positions[1:4],[series[0], 'CAGR',series[1]]): ax.text(x,-.68,s,ha='center',va='center',color=t['accent'],weight='bold',fontsize=11)
        ax.text(positions[4],-.68,'Implication',ha='left',va='center',color=t['accent'],weight='bold',fontsize=11)
        for i,g in enumerate(groups):
            row=d[d.panel==g].set_index('series'); ax.text(positions[0],i,g,va='center',weight='bold',fontsize=11,color=t['text'])
            for x,s in zip([positions[1],positions[3]],series):
                v=row.loc[s,'value']; ax.scatter(x,i,s=max(c['min_area'],v*c['area_scale']),color=t['colors'][0],edgecolors='none'); ax.text(x,i if v>=c['inside_threshold'] else i+.17,f'${v:g}',ha='center',va='center',fontsize=10,color=t['text'])
            ax.text(positions[2],i,f"+{row.loc['CAGR','value']:g}%",ha='center',va='center',fontsize=11,color=t['text'])
            ax.text(positions[4],i,c['implications'].get(g,''),ha='left',va='center',fontsize=10,color=t['text'])
            if i<len(groups)-1: ax.axhline(i+.5,color=t['line'],lw=.7)
    elif kind=='paired_grid':
        groups=list(d.panel.unique()); metrics=c['metrics']; years=c['series']; gs=fig.add_gridspec(2,len(groups),**c['grid']); maxv=d[d.series.isin(years)].value.max()
        for j,g in enumerate(groups):
            for i,m in enumerate(metrics):
                ax=fig.add_subplot(gs[i,j]); ax.set_facecolor(t['background']); sub=d[(d.panel==g)&(d.metric==m)].set_index('series'); vals=[sub.loc[y,'value'] for y in years]; bars=ax.bar([0,1],vals,width=.62,color=t['colors'][i]); ax.set_ylim(0,maxv*1.5); ax.set_xlim(-.6,1.6); ax.set_xticks([0,1],years,fontsize=9); ax.set_yticks([]); ax.tick_params(length=0); [s.set_visible(False) for s in ax.spines.values()]
                if i==0: ax.set_title(g,fontsize=11,weight='bold',pad=5,color=t['text'])
                for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+maxv*.018,f'{v:,.0f}',ha='center',fontsize=10,weight='bold',color=t['text'])
                ax.text(.5,.91,f"+{sub.loc['CAGR','value']:g}% per year",transform=ax.transAxes,ha='center',fontsize=10,weight='bold',bbox=dict(boxstyle='round,pad=.35',facecolor=t['cards'][i],edgecolor='none'),color=t['text'])
        for i,m in enumerate(metrics): fig.text(.04,c['row_y'][i],c['row_labels'][m],va='center',fontsize=10,color=t['text'],weight='bold')
    elif kind=='rank_grid':
        groups=list(d.panel.unique()); ncol=c['columns']; nrow=(len(groups)+ncol-1)//ncol; gs=fig.add_gridspec(nrow,ncol,**c['grid']); maxv=max(d.value.max()*1.35,1)
        handles=[Patch(facecolor=t['colors'][i],label=s) for i,s in enumerate(c['series'])]; fig.legend(handles=handles,loc='upper left',bbox_to_anchor=(.035,.885),ncol=len(handles),frameon=False,fontsize=10)
        for k,g in enumerate(groups):
            ax=fig.add_subplot(gs[k//ncol,k%ncol]); ax.set_facecolor(t['background']); sub=d[d.panel==g].sort_values('order'); vals=sub.value.to_numpy(); bars=ax.bar(range(len(vals)),vals,width=.8,color=[t['colors'][c['series'].index(s)] for s in sub.series]); ax.set_ylim(0,maxv); ax.set_xlim(-.55,len(vals)-.45); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(g,loc='left',fontsize=11,weight='bold',color=t['text']); [s.set_visible(False) for s in ax.spines.values()]; ax.spines['bottom'].set_visible(True); ax.spines['bottom'].set_color(t['text'])
            for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+maxv*.025,f'{v:g}%',ha='center',fontsize=10,color=t['text'])
    else: raise ValueError('Unsupported kind')
    fig.text(.04,.035,c['footnote'],fontsize=8,color=t['muted'],va='bottom',wrap=True)
    return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',default='source.png'); p.add_argument('--dpi',type=int,default=200); a=p.parse_args(); root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); data=pd.read_csv(root/'data.csv'); fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
if __name__=='__main__': main()
