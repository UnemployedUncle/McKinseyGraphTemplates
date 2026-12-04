from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def render(data, theme, context):
    d = data.sort_values('order').reset_index(drop=True)
    cols = context['series']
    vals = d[cols].to_numpy(float)
    if d.order.duplicated().any() or d.category.duplicated().any() or not np.isfinite(vals).all() or (vals < 0).any() or (vals > 100).any():
        raise ValueError('Unique categories and finite percentages in [0,100] required')
    if len(cols) != len(theme['colors']):
        raise ValueError('Colors must match series')
    fig, ax = plt.subplots(figsize=theme['figsize'])
    fig.patch.set_facecolor('white')
    fig.subplots_adjust(**theme['margins'])
    fig.text(.025,.965,context['title'],fontsize=theme['title_size'],weight='bold',va='top',color=theme['ink'],fontfamily=theme.get('title_family','sans-serif'))
    fig.text(.025,.88,context['subtitle'],fontsize=10,va='top',color=theme['ink'])
    pos = np.arange(len(d)); labels = [str(x).replace(' / ', ' /\n') if context.get('wrap_slash') else str(x) for x in d.category]
    if context['kind']=='stacked_column':
        bottom=np.zeros(len(d))
        for i,col in enumerate(cols):
            v=vals[:,i]
            ax.bar(pos,v,bottom=bottom,width=theme['bar_width'],color=theme['colors'][i],label=context['labels'][i])
            for x,y,b in zip(pos,v,bottom):
                ax.text(x,b+y/2,f'{y:g}',ha='center',va='center',fontsize=theme['label_size'],weight='bold',color=theme['label_colors'][i])
            bottom+=v
        ax.set_xticks(pos,labels); ax.set_ylim(0,max(bottom)*1.08)
        ax.set_xlim(-.55,len(d)-.45); ax.tick_params(axis='x',length=0,labelsize=9); ax.set_yticks([])
        ax.legend(loc='center left',bbox_to_anchor=(1.02,.50),frameon=False,fontsize=9,reverse=True)
        ax.spines['bottom'].set_visible(False)
    else:
        width=theme['bar_width']; offsets=(np.arange(len(cols))-(len(cols)-1)/2)*width*1.12
        scale=max(1,float(vals.max())); delta_cols=context.get('delta_columns',[])
        ax.set_xlim(0,scale*(1.8 if delta_cols else 1.19))
        for i,col in enumerate(cols):
            y=pos+offsets[i]; v=vals[:,i]
            ax.barh(y,v,height=width,color=theme['colors'][i],label=context['labels'][i])
            for xx,yy in zip(v,y): ax.text(xx+scale*.012,yy,format(xx,context['number_format'])+context['suffix'],va='center',fontsize=theme['label_size'],color=theme['ink'])
            if delta_cols:
                for dv,yy in zip(d[delta_cols[i]],y):
                    ax.text(scale*1.49,yy,('0' if dv==0 else f'{dv:+g} pp'),ha='center',va='center',fontsize=theme['label_size'],color=theme['ink'])
        if delta_cols:
            ax.text(scale*1.49,1.02,context['delta_title'],transform=ax.get_xaxis_transform(),ha='center',va='bottom',fontsize=9)
        ax.set_yticks(pos,labels); ax.invert_yaxis(); ax.set_xticks([]); ax.tick_params(axis='y',length=0,labelsize=10)
        ax.legend(loc='lower left',bbox_to_anchor=(0,1.02),ncol=len(cols),frameon=False,fontsize=9,borderaxespad=0)
        ax.spines['bottom'].set_visible(False); ax.spines['left'].set_color('#777777')
    for sp in ('top','right'): ax.spines[sp].set_visible(False)
    if context['kind']=='stacked_column': ax.spines['left'].set_visible(False)
    fig.text(.025,.025,context['footnote'],fontsize=8,color='#555555',va='bottom')
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200)
    args=p.parse_args(); root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text())
    fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][args.theme],cfg['CONTEXT']); fig.savefig(args.output,dpi=args.dpi); plt.close(fig)

if __name__=='__main__': main()
