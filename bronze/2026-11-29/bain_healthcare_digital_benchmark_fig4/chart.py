import argparse
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def render(data, theme, context):
    rows = sorted(data, key=lambda r: int(r['order']))
    values = [float(r['value']) for r in rows]
    if not values or any(not 0 <= v <= 100 for v in values):
        raise ValueError('Expected percentage values in [0, 100]')
    fig, ax = plt.subplots(figsize=theme['figsize'])
    fig.subplots_adjust(**theme['margins'])
    y = list(range(len(rows)))
    ax.barh(y, values, height=theme['bar_height'], color=[theme['colors'][r['group']] for r in rows])
    ax.set_yticks(y, [context['labels'].get(r['category'], r['category']) for r in rows], fontsize=theme['label_size'])
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.09 if max(values) else 100)
    ax.set_ylim(len(rows)-.5,-.5)
    ax.set_xticks([])
    ax.tick_params(axis='y', length=0, pad=theme['label_pad'])
    for s in ax.spines.values(): s.set_visible(False)
    ax.spines['left'].set_visible(True)
    ax.spines['left'].set_color(theme['axis_color'])
    for yi,v in zip(y,values):
        ax.text(v+max(values)*.006,yi,f'{v:g}{context["suffix"]}',va='center',fontsize=theme['label_size'],color=theme['text'])
    fig.text(theme['title_x'],theme['title_y'],context['title'],ha='left',va='top',fontsize=theme['title_size'],color=theme['text'])
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--data',default='data.csv');p.add_argument('--config',default='config.json');p.add_argument('--theme',choices=['source','neutral'],default='source');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200)
    a=p.parse_args(); cfg=json.loads(Path(a.config).read_text());
    with open(a.data,newline='',encoding='utf-8') as f: data=list(csv.DictReader(f))
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']);Path(a.output).parent.mkdir(parents=True,exist_ok=True);fig.savefig(a.output,dpi=a.dpi,facecolor='white');plt.close(fig)
if __name__=='__main__': main()
