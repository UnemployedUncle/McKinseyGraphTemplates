from pathlib import Path
import argparse, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
BASE = Path(__file__).resolve().parent
CONFIG = json.loads((BASE / 'config.json').read_text())
THEME, CONTEXT = CONFIG['THEME'], CONFIG['CONTEXT']

def render(data, theme, context):
    c, t = context, theme
    groups = data.sort_values('group_order')['category'].unique()
    series = data.sort_values('series_order')['series'].unique()
    assert len(series) == len(t['colors'])
    assert not data.duplicated(['category','series']).any()
    assert data['value'].between(0,100).all()
    fig, ax = plt.subplots(figsize=t['figsize'])
    fig.subplots_adjust(**t['margins'])
    from matplotlib.patches import Patch
    ax.set_title(c['title'], loc='left', fontsize=t['title_size'], pad=42)
    handles = [Patch(color=col, label=s) for s,col in zip(series,t['colors'])]
    ax.legend(handles=handles, loc='lower left', bbox_to_anchor=(0,1.015), ncol=len(series), frameon=False, fontsize=t['font_size'], handlelength=.8, columnspacing=.8)
    n=len(series); stride=n+1.8
    for i,g in enumerate(groups):
        sub=data[data.category==g].set_index('series').loc[series]
        y=i*stride+np.arange(n)
        ax.text(0,y[0]-.72,g,fontweight='bold',fontsize=t['font_size'],va='center')
        ax.barh(y,sub.value,height=.86,color=t['colors'])
        for yy,v in zip(y,sub.value):
            ax.text(v+c['label_pad'],yy,f'{v:g}%',va='center',fontsize=t['font_size'])
    ax.set_xlim(0,max(data.value.max()*1.08,1)); ax.set_ylim(-1.1,(len(groups)-1)*stride+n-.45); ax.invert_yaxis(); ax.axis('off')
    fig.text(.03,.018,c['source_note'],fontsize=8,color=t['note_color'])
    return fig

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--data', type=Path, default=BASE / 'data.csv')
    p.add_argument('--config', type=Path, default=BASE / 'config.json')
    p.add_argument('--theme', choices=['source','neutral'], default='source')
    p.add_argument('--output', type=Path, default=Path('source.png'))
    p.add_argument('--dpi', type=int, default=200)
    a = p.parse_args()
    cfg = json.loads(a.config.read_text())
    fig = render(pd.read_csv(a.data), cfg['THEME'][a.theme], cfg['CONTEXT'])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.output, dpi=a.dpi, facecolor=fig.get_facecolor())
    plt.close(fig)

if __name__ == '__main__':
    main()
