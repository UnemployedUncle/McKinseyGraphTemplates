from pathlib import Path
import argparse, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch


def validate(data, context):
    if data.empty or data.duplicated(['panel','period']).any():
        raise ValueError('Empty or duplicate observation')
    if context['mode']=='range_grid':
        if data[['low','high']].isna().any().any() or (data.low>data.high).any():
            raise ValueError('Invalid bounds')
    elif context['mode']=='mix':
        if not (data.low+data.high==100).all() or (data.total<=0).any() or (data[['low','high']]<0).any().any():
            raise ValueError('Invalid shares or total')
    elif context['mode']=='risk':
        if not np.allclose(data.low+data.high,data.total) or (data[['low','high']]<0).any().any() or (data.total>100).any():
            raise ValueError('Invalid risk components')
    else: raise ValueError('Unknown mode')


def render(data, theme, context):
    validate(data, context)
    groups=list(dict.fromkeys(data.panel))
    cols=context['columns']; rows=int(np.ceil(len(groups)/cols))
    fig, axs=plt.subplots(rows,cols,figsize=theme['size'],squeeze=False)
    fig.patch.set_facecolor(theme['background'])
    for a in axs.flat: a.set_visible(False)
    mode=context['mode']; colors=theme['colors']; fontsize=theme['fontsize']
    for i,g in enumerate(groups):
        a=axs.flat[i]; a.set_visible(True); a.set_facecolor(theme['background'])
        d=data[data.panel==g].sort_values('order'); x=np.arange(len(d))
        for s in a.spines.values(): s.set_visible(False)
        a.set_xticks(x,d.period.astype(str),fontsize=fontsize-1)
        a.tick_params(axis='both',length=0); a.set_yticks([])
        a.set_title(g,fontsize=fontsize+1,fontweight='bold',loc='center',pad=10)
        a.set_xlim(-.55,len(d)-.45)
        if mode=='range_grid':
            y=(d.low+d.high)/2
            a.bar(x,y,width=theme['bar_width'],color=[colors[int(s=='estimate')] for s in d.status])
            a.axhline(0,color='#222222',lw=.9)
            a.set_ylim(context['ylim'])
            for j,(lo,hi,v) in enumerate(zip(d.low,d.high,y)):
                label=f'{lo:g}' if lo==hi else f'{lo:g} to {hi:g}'
                a.annotate(label,(j,v),xytext=(0,3 if v>=0 else -3),textcoords='offset points',ha='center',va='bottom' if v>=0 else 'top',fontsize=fontsize)
        else:
            a.bar(x,d.low,width=theme['bar_width'],color=colors[0])
            a.bar(x,d.high,bottom=d.low,width=theme['bar_width'],color=colors[1])
            a.set_ylim(context['ylim']); a.axhline(0,color='#666666',lw=.8)
            for j,r in enumerate(d.itertuples()):
                h=r.low+r.high
                a.annotate(f'{r.total:g}'+context['total_suffix'],(j,h),xytext=(0,4),textcoords='offset points',ha='center',fontsize=fontsize,fontweight='bold' if mode=='mix' else 'normal')
                if context['segment_labels']:
                    for v,b,c in [(r.low,0,theme['label_colors'][0]),(r.high,r.low,theme['label_colors'][1])]:
                        a.text(j,b+v/2,f'{v:g}%',ha='center',va='center',color=c,fontsize=fontsize-1)
    fig.text(.05,.96,context['title'],ha='left',va='top',fontsize=theme['title_size'],fontweight='bold')
    fig.text(.05,.86,context['subtitle'],ha='left',va='top',fontsize=fontsize)
    if context['legend']:
        fig.legend(handles=[Patch(facecolor=c,label=l) for c,l in zip(colors,context['legend'])],loc='lower center',bbox_to_anchor=(.5,.10),frameon=False,ncol=len(colors),fontsize=fontsize-1)
    fig.text(.05,.025,context['note'],ha='left',va='bottom',fontsize=fontsize-2,color='#555555',wrap=True)
    fig.subplots_adjust(**theme['layout'])
    return fig


def main():
    base=Path(__file__).resolve().parent
    p=argparse.ArgumentParser(); p.add_argument('--data',type=Path,default=base/'data.csv'); p.add_argument('--config',type=Path,default=base/'config.json'); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',type=Path,default=Path('source.png')); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    cfg=json.loads(a.config.read_text()); fig=render(pd.read_csv(a.data),cfg['THEME'][a.theme],cfg['CONTEXT']); a.output.parent.mkdir(parents=True,exist_ok=True); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)

if __name__=='__main__': main()
