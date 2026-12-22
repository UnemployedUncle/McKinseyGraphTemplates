import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def render(data, theme, context):
    categories = context['categories']
    data = data.copy()
    data['category'] = data['category'].astype(str)
    series = context['series']
    if set(data['category']) != set(categories) or set(data['series']) != set(series):
        raise ValueError('Unexpected or missing category/series')
    if data.duplicated(['category', 'series']).any():
        raise ValueError('Duplicate keys')
    grid = data.pivot(index='category', columns='series', values='value').reindex(index=categories, columns=series)
    if grid.isna().any().any() or not np.isfinite(grid.to_numpy()).all():
        raise ValueError('Missing or nonfinite value')
    fig, ax = plt.subplots(figsize=context['figsize'])
    fig.patch.set_facecolor('white')
    colors = theme['colors']
    x = np.arange(len(categories))
    fig.subplots_adjust(**context['margins'])
    fig.text(.06, .94, context['title'], fontsize=14, weight='bold')
    fig.text(.06, .885, context['subtitle'], fontsize=10)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0, labelsize=10)
    ax.set_xticks(x, categories)
    if context['kind'] == 'line':
        for i, name in enumerate(series):
            values = grid[name].to_numpy()
            ax.plot(x, values, color=colors[i], lw=2.2)
            ax.annotate(name, (x[-1], values[-1]), xytext=(8, 0), textcoords='offset points', va='center', fontsize=10)
        ax.set_ylim(*context['ylim'])
        ax.set_yticks(context['yticks'])
        ax.set_xlim(0, len(x)-.35)
        ax.spines['left'].set_visible(True)
        ax.spines['bottom'].set_visible(True)
    else:
        width = context['bar_width']
        for i, name in enumerate(series):
            values = grid[name].to_numpy()
            pos = x + (i - (len(series)-1)/2)*width
            bars = ax.bar(pos, values, width*.96, color=colors[i], label=name)
            for bar, v in zip(bars, values):
                ax.annotate(f'{v:g}', (bar.get_x()+bar.get_width()/2, v), xytext=(0, 4 if v>=0 else -4), textcoords='offset points', ha='center', va='bottom' if v>=0 else 'top', fontsize=9)
        ax.axhline(0, color='#333333', lw=.9)
        ax.set_ylim(*context['ylim'])
        ax.set_yticks([])
        if context['kind'] == 'ratio':
            span = context['ylim'][1] - context['ylim'][0]
            y = float(grid.to_numpy().max()) + span*.16
            for j, cat in enumerate(categories):
                a,b = grid.loc[cat, series].to_numpy()
                if a<=0 or b<0:
                    raise ValueError('Ratio requires positive baseline and nonnegative comparison')
                left,right = j-width/2, j+width/2
                ax.plot([left,left,right],[a+span*.06,y,y],color='#53635b',lw=.8)
                ax.annotate('',(right,b+span*.07),(right,y),arrowprops=dict(arrowstyle='->',color='#53635b',lw=.8))
                ax.text(j,y,f'{b/a:.1f}x',ha='center',va='center',color='white',fontsize=9,bbox=dict(facecolor=theme['badge'],edgecolor='none',boxstyle='round,pad=.24'))
            if 'blended_average' in data and (data.groupby('category')['blended_average'].nunique(dropna=False)!=1).any():
                raise ValueError('Inconsistent blended average')
            extra = data.drop_duplicates('category').set_index('category').reindex(categories)
            if 'blended_average' in extra:
                for j,v in enumerate(extra['blended_average']):
                    ax.text(j,-.13,f'{v:g}',transform=ax.get_xaxis_transform(),ha='center',fontsize=10,bbox=dict(facecolor='#e6e8df',edgecolor='none',boxstyle='round,pad=.3'))
                fig.text(.06,.19,'Overall average by generation (USD)',fontsize=9)
        if context['kind'] == 'grouped':
            for i in context.get('separators', []):
                ax.axvline(i+.5,color='#b0b0b0',lw=.8,ls='--')
            for label, start, end in context.get('groups', []):
                ax.text((start+end)/2,1.05,label,transform=ax.get_xaxis_transform(),ha='center',fontsize=10,weight='bold')
        ax.legend(loc='upper center',bbox_to_anchor=(.5,context['legend_y']),ncol=context['legend_cols'],frameon=False,fontsize=9)
    fig.text(.06,.035,context['source_note'],fontsize=8,color='#555555',wrap=True)
    return fig


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--theme',choices=['source','neutral'],default='neutral')
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--dpi',type=int,default=200)
    args=p.parse_args()
    root=Path(__file__).resolve().parent
    cfg=json.loads((root/'config.json').read_text())
    fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][args.theme],cfg['CONTEXT'])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(args.output,dpi=args.dpi)
    plt.close(fig)
