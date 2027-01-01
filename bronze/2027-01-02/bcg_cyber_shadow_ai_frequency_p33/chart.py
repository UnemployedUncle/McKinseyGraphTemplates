import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.patches import Patch


def geometry(data, context):
    d = data.copy()
    levels = context['levels']
    if d.duplicated(['event','frequency']).any() or not d['share_pct'].between(0,100).all():
        raise ValueError('Duplicate category or invalid share')
    if not d['frequency'].isin(levels).all() or len(set(levels)) != len(levels):
        raise ValueError('Unknown or duplicate frequency')
    groups = d.groupby('event', sort=False)
    if not all(set(g.frequency) == set(levels) and g['base_n'].nunique() == 1 and g.base_n.iloc[0] > 0 for _,g in groups):
        raise ValueError('Incomplete response scale or inconsistent base')
    d['row'] = pd.factorize(d.event, sort=False)[0]
    d['order'] = d.frequency.map({v:i for i,v in enumerate(levels)})
    d = d.sort_values(['row','order']).reset_index(drop=True)
    total = d.groupby('event').share_pct.transform('sum')
    if ((total-100).abs() > context['rounding_tolerance_pp']).any():
        raise ValueError('Response shares fail closure')
    d['width'] = 100*d.share_pct/total
    d['left'] = d.groupby('event').width.cumsum()-d.width
    d['midpoint'] = d.left+d.width/2
    d['tail_reported_sum_pct'] = d.iloc[::-1].groupby('event').share_pct.cumsum().iloc[::-1]
    d['tail_display_pct'] = d.iloc[::-1].groupby('event').width.cumsum().iloc[::-1]
    return d


def render(data, theme, context):
    d = geometry(data, context)
    fig, ax = plt.subplots(figsize=theme['figsize'], facecolor=theme['background'])
    ax.set_facecolor(theme['background'])
    colors = dict(zip(context['levels'],theme['colors']))
    for r in d.itertuples():
        ax.barh(r.row,r.width,left=r.left,height=.58,color=colors[r.frequency])
        if r.width > 0:
            ax.text(r.midpoint,r.row,f'{r.share_pct:g}',ha='center',va='center',fontsize=theme['label_size'],weight='bold',color=theme['label_colors'][r.order])
    rows = d.drop_duplicates('row')
    ax.set_yticks(rows.row,labels=[context.get('labels',{}).get(e,e) for e in rows.event],fontsize=theme['label_size'])
    ax.set_xlim(0,100); ax.set_xticks([]); ax.tick_params(axis='y',length=0,pad=12)
    ax.invert_yaxis()
    for s in ax.spines.values(): s.set_visible(False)
    for y in np.arange(-.5,len(rows),1): ax.axhline(y,color=theme['rule'],lw=.7,zorder=0)
    ax.legend(handles=[Patch(color=colors[v],label=v) for v in context['levels']],loc='upper center',bbox_to_anchor=(.5,-.10),ncol=len(colors),frameon=False,fontsize=10)
    fig.text(.035,.92,context['title'],fontsize=theme['title_size'],color=theme['ink'],weight='semibold')
    fig.text(.035,.81,context['subtitle'],fontsize=11,color=theme['ink'])
    fig.text(.035,.065,context['footnote'].format(bases=', '.join(str(n) for n in rows.base_n)),fontsize=9,color=theme['ink'])
    fig.subplots_adjust(left=theme['left'],right=.98,top=.72,bottom=.23)
    return fig


if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='neutral'); p.add_argument('--output',required=True); p.add_argument('--geometry'); p.add_argument('--dpi',type=int,default=200); args=p.parse_args()
    root=Path(__file__).resolve().parent; cfg=json.loads((root/'config.json').read_text()); data=pd.read_csv(root/'data.csv')
    if args.geometry: geometry(data,cfg['CONTEXT']).to_csv(args.geometry,index=False)
    fig=render(data,cfg['THEME'][args.theme],cfg['CONTEXT']); fig.savefig(args.output,dpi=args.dpi); plt.close(fig)
