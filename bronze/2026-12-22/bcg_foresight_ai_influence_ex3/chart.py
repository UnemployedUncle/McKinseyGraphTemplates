import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def validate(data, context):
    fields = ['category', 'metric', 'value', 'unit', 'period', 'denominator', 'provenance']
    if not set(fields) <= set(data):
        raise ValueError('Missing input columns')
    if data.duplicated(['category', 'metric']).any() or data[fields].isna().any().any():
        raise ValueError('Duplicate or missing input')
    p = data.pivot(index='category', columns='metric', values='value').reindex(context['categories'])
    if set(data.category) != set(context['categories']) or set(data.metric) != set(context['metrics']) or p.isna().any().any():
        raise ValueError('Unexpected category/metric or incomplete grid')
    if not np.isfinite(p.to_numpy()).all():
        raise ValueError('Nonfinite values')
    for metric in context['percent_metrics']:
        if not p[metric].between(0, 100).all():
            raise ValueError('Percent outside bounds')
    if context['kind'] == 'stacked' and not np.allclose(p[context['metrics']].sum(axis=1), 100):
        raise ValueError('Composition must sum to 100')
    return p


def render(data, theme, context):
    p = validate(data, context)
    n = len(p)
    y = np.arange(n)
    fig, ax = plt.subplots(figsize=context['figsize'])
    fig.subplots_adjust(**context['margins'])
    fig.patch.set_facecolor(theme['background'])
    ax.set_facecolor(theme['background'])
    fg = theme['text']
    colors = theme['colors']
    metrics = context['metrics']
    kind = context['kind']
    if kind == 'rank_table':
        ax.set_xlim(0, 1)
        for i, (_, row) in enumerate(p.iterrows()):
            ax.text(.02, i, str(i+1), va='center', color=fg, fontsize=10)
            ax.text(.13, i, p.index[i], va='center', color=fg, fontsize=11)
            ax.scatter(.72, i, s=1050, c=colors[0], edgecolors='none')
            ax.text(.72, i, f'{row[metrics[0]]:g}%', va='center', ha='center', color=fg, fontsize=11)
            ax.text(.99, i, f'{row[metrics[1]]:+g}pp', va='center', ha='right', color=fg, fontsize=11)
        for i in range(n-1):
            ax.axhline(i+.5, color=theme['line'], lw=.75)
        ax.text(.99, 1.035, context['change_header'], transform=ax.transAxes, ha='right', va='bottom', color=fg, fontsize=9)
    elif kind == 'stacked':
        left = np.zeros(n)
        for j, m in enumerate(metrics):
            v = p[m].to_numpy()
            ax.barh(y, v, left=left, height=.47, color=colors[j], label=context['series_labels'][j])
            for i, val in enumerate(v):
                if val:
                    ax.text(left[i]+val/2, i, f'{val:g}', ha='center', va='center', color=theme['label_colors'][j], fontsize=10)
            left += v
        ax.set_xlim(0, 100)
        ax.set_yticks(y, p.index, fontsize=10, color=fg)
        for group in context.get('groups', []):
            start, end = group['rows']
            ax.plot([-.75, -.75], [start-.3, end+.3], transform=ax.get_yaxis_transform(), color=colors[1], lw=1.2, clip_on=False)
            ax.text(-.79, (start+end)/2, group['name'], transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=9, color=fg, clip_on=False)
        for i in range(n-1):
            ax.axhline(i+.5, color=theme['line'], lw=.7, ls='--')
        ax.legend(loc='upper center', bbox_to_anchor=(.5,-.035), ncol=len(metrics), frameon=False, fontsize=9)
    elif kind == 'paired':
        ax.set_xlim(0, context['xmax'])
        for j, m in enumerate(metrics):
            pos = y + (j-.5)*.27
            vals = p[m].to_numpy()
            ax.barh(pos, vals, height=.26, color=colors[j], label=context['series_labels'][j])
            for i, val in enumerate(vals):
                ax.text(val+.25, pos[i], f'{val:g}%', va='center', color=fg, fontweight='bold', fontsize=10)
        for i, label in enumerate(p.index):
            ax.text(0, i-.43, label, va='center', color=fg, fontsize=10)
        ax.legend(loc='lower left', bbox_to_anchor=(0,1.015), frameon=False, ncol=2, fontsize=9, borderaxespad=0)
    else:
        raise ValueError('Unsupported kind')
    ax.set_ylim(n-.47, -.64)
    ax.tick_params(axis='both', length=0)
    ax.set_xticks([])
    if kind != 'stacked':
        ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(context['margins']['left'] if kind != 'stacked' else .025, .96, context['title'], fontsize=14, color=fg, weight='bold', va='top')
    fig.text(.025, .895, context['subtitle'], fontsize=10, color=fg, va='top')
    fig.text(.025, .025, context['source_note'], fontsize=8, color=fg, va='bottom')
    return fig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--theme', choices=['source','neutral'], default='source')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--dpi', type=int, default=200)
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    cfg = json.loads((base/'config.json').read_text(encoding='utf-8'))
    fig = render(pd.read_csv(base/'data.csv'), cfg['THEME'][args.theme], cfg['CONTEXT'])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=args.dpi)
    plt.close(fig)


if __name__ == '__main__':
    main()
