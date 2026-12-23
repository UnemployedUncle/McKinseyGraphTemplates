import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def render(data, theme, context):
    c, t = context, theme
    fig, ax = plt.subplots(figsize=c['figsize'])
    fig.patch.set_facecolor(t['background'])
    ax.set_facecolor(t['background'])
    fig.subplots_adjust(**c['margins'])
    fig.text(c.get('title_left',c['margins']['left']), .96, c['title'], va='top', fontsize=15, weight='bold', color=t['ink'])
    fig.text(c.get('title_left',c['margins']['left']), .86, c['subtitle'], va='top', fontsize=10, color=t['ink'])
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.tick_params(length=0, labelcolor=t['ink'])
    p = t['colors']
    categories = data['category'].drop_duplicates().tolist()
    series = c['series']
    d = data.pivot(index='category', columns='series', values='value').reindex(index=categories, columns=series)
    if d.isna().any().any(): raise ValueError('Missing or incomplete series')
    if c['kind'] == 'column':
        vals = d.iloc[:,0].to_numpy(); x = np.arange(len(vals));
        ax.bar(x, vals, width=.56, color=[p[1] if k==c['forecast_category'] else p[0] for k in categories])
        ax.set_xticks(x, categories); ax.set_yticks([]); ax.axhline(0,color=t['ink'],lw=1)
        ax.set_ylim(0,max(vals)*1.38)
        for i,v in enumerate(vals): ax.text(i,v+max(vals)*.025,('~' if categories[i]==c['forecast_category'] else '')+f'{v:g}',ha='center',fontsize=12)
        i,j=[categories.index(k) for k in c['arrow_categories']]
        y0,y1=vals[i]+max(vals)*.21,vals[j]+max(vals)*.21
        ax.annotate('',xy=(j,y1),xytext=(i,y0),arrowprops={'arrowstyle':'-|>','lw':2.4,'color':t['ink']})
        ax.text((i+j)/2,(y0+y1)/2,c.get('arrow_label') or f'{(vals[j]/vals[i]-1)*100:+.0f}%',ha='center',va='center',bbox={'boxstyle':'round,pad=.22','fc':t['background'],'ec':t['ink']})
    elif c['kind']=='paired':
        y=np.arange(len(categories)); w=.30
        for i,s in enumerate(series):
            v=d[s].to_numpy(); pos=y+(i-.5)*w
            ax.barh(pos,v,height=w*.73,color=p[i],label=s)
            for a,b in zip(pos,v): ax.text(b+1,a,f'{b:g}',va='center',fontsize=10)
        for z in y+.5: ax.axhline(z,color=t['grid'],lw=.7)
        ax.set_yticks(y,categories); ax.invert_yaxis(); ax.set_xlim(0,max(100 if c.get('show_axis') else 0,d.max().max()*1.18)); ax.set_xticks([])
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.035),ncol=len(series),frameon=False)
    elif c['kind']=='stacked':
        y=np.arange(len(categories)); base=np.zeros(len(y)); totals=d.sum(axis=1).to_numpy()
        if np.any(totals<=0): raise ValueError('Invalid composition total')
        for i,s in enumerate(series):
            raw=d[s].to_numpy(); width=raw/totals*100 if c['normalize_widths'] else raw
            ax.barh(y,width,left=base,height=.65,color=p[i],edgecolor=t['background'],linewidth=.7,label=s)
            for k,(a,b,v) in enumerate(zip(base,width,raw)):
                ax.text(a+b*.5,k,f'{v:g}%',va='center',ha='center',fontsize=10,color=t['label_colors'][i],weight='bold')
            base+=width
        ax.set_yticks(y,categories); ax.invert_yaxis(); ax.set_xlim(0,100); ax.set_xticks([])
        ax.legend(loc='lower left',bbox_to_anchor=(0,1.04),ncol=len(series),frameon=False,fontsize=9)
    else: raise ValueError('Unknown kind')
    fig.text(c['margins']['left'], .035, c['footnote'], fontsize=8, color=t['ink'], va='bottom')
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',type=Path,required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); data=pd.read_csv(root/'data.csv',dtype={'category':str,'series':str})
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']); a.output.parent.mkdir(parents=True,exist_ok=True); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)

if __name__=='__main__': main()
