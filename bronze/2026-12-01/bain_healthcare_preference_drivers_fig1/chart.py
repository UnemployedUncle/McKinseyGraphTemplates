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

def render(data, theme, context):
    d = data.sort_values('order')
    if d.category.duplicated().any() or not d.value.between(0, 100).all():
        raise ValueError('Expected unique categories and percentages in [0,100]')
    fig, ax = plt.subplots(figsize=theme['figsize'], facecolor=theme['background'])
    ax.set_facecolor(theme['background'])
    fig.subplots_adjust(**theme['margins'])
    y = np.arange(len(d))
    colors = [theme['highlight'] if flag else theme['base'] for flag in d.highlight]
    ax.barh(y, d.value, color=colors, height=theme['bar_height'])
    ax.set_yticks(y, d.category, fontsize=theme['font_size'])
    ax.invert_yaxis()
    ax.set_xlim(0, max(context['xmax'], float(d.value.max())*1.08))
    ax.set_xticks([])
    ax.tick_params(axis='y', length=0, pad=7)
    for s in ax.spines.values(): s.set_visible(False)
    ax.axvline(0, color=theme['baseline'], lw=.8)
    for yy, val in zip(y,d.value):
        ax.annotate(f'{val:g}{context["unit_suffix"]}', (val,yy), xytext=(3,0),
                    textcoords='offset points', va='center', fontsize=theme['font_size'])
    fig.text(theme['title_x'], theme['title_y'], context['title'], fontsize=theme['title_size'], va='top')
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
