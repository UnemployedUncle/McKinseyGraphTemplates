from pathlib import Path
import argparse, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
BASE = Path(__file__).resolve().parent
CONFIG = json.loads((BASE / 'config.json').read_text(encoding='utf-8'))
THEME, CONTEXT = CONFIG['THEME'], CONFIG['CONTEXT']

from matplotlib.patches import FancyBboxPatch

def render(data, theme, context):
    series = context['series']
    stack = data[data.kind=='component'].pivot(index='year',columns='series',values='value').sort_index()[series]
    totals = data[data.kind=='total'].set_index('year').value.reindex(stack.index)
    cagr = data[data.kind=='cagr'].set_index('series').value.reindex(series)
    if stack.isna().any().any() or totals.isna().any() or cagr.isna().any() or (stack<0).any().any():
        raise ValueError('Incomplete or negative component data')
    if (abs(stack.sum(axis=1)-totals)>context['rounding_tolerance']).any():
        raise ValueError('Reported totals exceed rounding tolerance')
    fig = plt.figure(figsize=theme['figsize'],facecolor=theme['background'])
    gs = fig.add_gridspec(1,2,width_ratios=theme['panel_ratios'],**theme['margins'])
    ax, side = fig.add_subplot(gs[0,0]), fig.add_subplot(gs[0,1])
    for a in (ax,side): a.set_facecolor(theme['background'])
    x=np.arange(len(stack)); bottom=np.zeros(len(stack))
    for i,s in enumerate(series):
        values=stack[s].to_numpy()
        ax.bar(x,values,bottom=bottom,width=theme['bar_width'],color=theme['colors'][i])
        for xx,lo,v in zip(x,bottom,values):
            ax.text(xx,lo+v/2,f'{v:g}',ha='center',va='center',fontsize=theme['label_size'],color=theme['label_colors'][i])
        bottom+=values
    for xx,t,h in zip(x,totals,bottom):
        ax.annotate(f'{t:g}',(xx,h),xytext=(0,4),textcoords='offset points',ha='center',fontsize=theme['font_size'],fontweight='bold')
    ax.set_ylim(0,max(totals)*1.22); ax.set_xlim(-.65,len(x)-.35)
    ax.set_xticks(x,stack.index.astype(int),fontsize=theme['font_size']); ax.set_yticks([]); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.spines['bottom'].set_visible(True); ax.spines['bottom'].set_color('#888888')
    ax.set_title(context['left_title'],loc='left',fontsize=theme['font_size']+2,fontweight='bold')
    slope=(totals.iloc[-1]/totals.iloc[0])**(1/(int(stack.index[-1])-int(stack.index[0])))-1
    y0=totals.iloc[0]+max(totals)*.18; y1=totals.iloc[-1]+max(totals)*.12
    ax.annotate('',xy=(x[-1],y1),xytext=(x[0],y0),arrowprops={'arrowstyle':'->','color':'#666666','lw':1})
    ax.text(np.mean(x),(y0+y1)/2,f'+{slope:.0%} CAGR',ha='center',va='center',fontsize=theme['font_size'],fontweight='bold',color='white',bbox={'facecolor':theme['colors'][0],'edgecolor':'none','pad':3})
    side.set_axis_off(); side.set_xlim(0,1); side.set_ylim(0,1)
    side.text(0,1.025,context['right_title'],fontsize=theme['font_size']+2,fontweight='bold')
    side.text(.99,1.025,context['cagr_title'],ha='right',fontsize=theme['font_size'])
    for row,i in enumerate(reversed(range(len(series)))):
        s=series[i]; y=.78-row*.235
        side.add_patch(FancyBboxPatch((0,y),1,.19,boxstyle='round,pad=0.0,rounding_size=.045',facecolor=theme['colors'][i],edgecolor='none'))
        side.text(.025,y+.125,context['display_names'][i],fontsize=theme['font_size'],fontweight='bold',color=theme['label_colors'][i])
        side.text(.025,y+.047,context['descriptions'][i],fontsize=theme['small_size'],color=theme['label_colors'][i])
        side.text(.97,y+.11,f'+{cagr[s]:g}%',ha='right',va='center',fontsize=theme['title_size']-2,color=theme['label_colors'][i])
    fig.text(.04,.96,context['title'],fontsize=theme['title_size'],va='top',fontfamily='serif')
    fig.text(.04,.04,context['footnote'],fontsize=theme['small_size'],va='bottom')
    return fig

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--data', type=Path, default=BASE/'data.csv')
    p.add_argument('--config', type=Path, default=BASE/'config.json')
    p.add_argument('--theme', choices=['source','neutral'], default='source')
    p.add_argument('--output', type=Path, default=BASE/'source.png')
    p.add_argument('--dpi', type=int, default=200)
    a = p.parse_args()
    cfg = json.loads(a.config.read_text(encoding='utf-8'))
    fig = render(pd.read_csv(a.data), cfg['THEME'][a.theme], cfg['CONTEXT'])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.output, dpi=a.dpi, facecolor=fig.get_facecolor())
    plt.close(fig)
