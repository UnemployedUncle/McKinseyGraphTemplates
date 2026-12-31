from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def geometry(data, context):
    d = data.copy()
    if d.empty:
        raise ValueError('Empty data')
    if context['kind']=='threshold' and {'success_count','eligible_count'} <= set(d.columns):
        if d[['success_count','eligible_count']].isna().any().any() or (d.eligible_count<=0).any() or (d.success_count<0).any() or (d.success_count>d.eligible_count).any():
            raise ValueError('Invalid counts')
        if (d.groupby('period').eligible_count.nunique()!=1).any():
            raise ValueError('Cohort denominator must be fixed within period')
        d['value_pct'] = 100*d.success_count/d.eligible_count
    if 'value_pct' not in d or d.value_pct.isna().any() or not d.value_pct.between(0, 100).all():
        raise ValueError('Expected complete percentages in [0,100]')
    if context['kind'] == 'bridge':
        top = d[d.role == 'total']
        parts = d[d.role == 'component'].copy().sort_values('order')
        inside = d[d.role == 'inside']
        if len(top)!=1 or len(inside)!=1 or parts.empty or parts.order.duplicated().any():
            raise ValueError('Expected two totals and unique ordered components')
        total = float(top.value_pct.iloc[0]); internal = float(inside.value_pct.iloc[0])
        if not np.isclose(total+internal,100):
            raise ValueError('Internal and external must sum to 100')
        diff = total - parts.value_pct.sum()
        if abs(diff)>context['rounding_tolerance_pp'] or parts.value_pct.sum()<=0:
            raise ValueError('Unreconciled components')
        parts['display_height'] = parts.value_pct * total / parts.value_pct.sum()
        parts['top'] = total - parts.display_height.cumsum().shift(fill_value=0)
        parts['bottom'] = parts.top - parts.display_height
        parts['x'] = np.arange(1,len(parts)+1)
        parts['midpoint'] = (parts.top+parts.bottom)/2
        parts['rounding_gap_pp'] = diff
        return parts
    if context['kind'] == 'threshold':
        if d.duplicated(['period','threshold_pct']).any():
            raise ValueError('Duplicate period/threshold')
        if sorted(d.period.unique()) != sorted(context['periods']):
            raise ValueError('Unexpected periods')
        if d.threshold_pct.isna().any() or not d.threshold_pct.between(0,100).all():
            raise ValueError('Invalid penetration threshold')
        thresholds=sorted(d.threshold_pct.unique())
        for _,g in d.groupby('period'):
            g=g.sort_values('threshold_pct')
            if list(g.threshold_pct)!=thresholds or (g.value_pct.diff().dropna()>1e-9).any():
                raise ValueError('Threshold coverage must match and be nonincreasing')
        d=d.sort_values(['period','threshold_pct']).copy()
        d['exclusive_pct']=d.value_pct-d.groupby('period').value_pct.shift(-1,fill_value=0)
        n=len(context['periods']); width=context['bar_width']
        d['x']=d.threshold_pct.map({v:i for i,v in enumerate(thresholds)})+(d.period.map({v:i for i,v in enumerate(context['periods'])})-(n-1)/2)*width
        return d
    raise ValueError('Unsupported kind')


def render(data, theme, context):
    g=geometry(data,context)
    fig,ax=plt.subplots(figsize=theme['figsize'],facecolor=theme['background'])
    ax.set_facecolor(theme['background'])
    fig.subplots_adjust(**context['margins'])
    fig.text(.045,.91,context['title'],fontsize=theme['title_size'],weight='bold',color=theme['text'],va='top')
    fig.text(.045,.82,context['subtitle'],fontsize=11,color=theme['text'],va='top')
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,labelsize=10,colors=theme['text'])
    if context['kind']=='bridge':
        total=float(data.loc[data.role=='total','value_pct'].iloc[0]); inside=float(data.loc[data.role=='inside','value_pct'].iloc[0])
        w=context['bar_width']
        # Inset represents a separate 100% denominator; main bridge uses total as its scale.
        ax.bar(-1.55,total/100*total,bottom=inside/100*total,width=1.05,color=theme['accent'])
        ax.bar(-1.55,inside/100*total,width=1.05,color=theme['dark'])
        ax.text(-1.55,total*(inside+total/2)/100,f'{total:g}%\nExternal',ha='center',va='center',color='white',fontsize=15)
        ax.text(-1.55,total*inside/200,f'{inside:g}%\nIn-house',ha='center',va='center',color='white',fontsize=15)
        ax.bar(0,total,width=w,color=theme['accent']); ax.text(0,total/2,f'{total:g}',ha='center',va='center',color='white',weight='bold')
        for r in g.itertuples():
            ax.bar(r.x,r.display_height,bottom=r.bottom,width=w,color=theme['component'])
            ax.plot([r.x-1+w/2,r.x-w/2],[r.top,r.top],color=theme['component'],lw=.9)
            y=r.midpoint if r.display_height>=4 else r.top+1.1
            ax.text(r.x,y,f'{r.value_pct:g}',ha='center',va='center',weight='bold',color=theme['text'])
        ax.set_xticks([-1.55,0,*g.x],['Total','External\npartners',*g.label]); ax.set_xlim(-2.3,len(g)+.55); ax.set_ylim(-.2,max(total*1.08,1)); ax.set_yticks([])
        footer=context['footer']+f'\nReported parts sum to {g.value_pct.sum():g}%; geometry scaled to {total:g}% (rounding gap {g.rounding_gap_pp.iloc[0]:g} pp). Labels unchanged.'
    else:
        width=context['bar_width']; periods=context['periods']; thresholds=sorted(g.threshold_pct.unique())
        for i,p in enumerate(periods):
            a=g[g.period==p]; ax.bar(a.x,a.value_pct,width=width,color=theme['colors'][i%len(theme['colors'])],label=p)
            for r in a.itertuples(): ax.text(r.x,r.value_pct+.7,f'{r.value_pct:g}%',ha='center',va='bottom',fontsize=10,color=theme['text'])
        ax.set_xticks(np.arange(len(thresholds)),[f'≥{v:g}%' for v in thresholds]); ax.set_yticks([]); ax.set_ylim(0,max(5,g.value_pct.max()*1.25)); ax.axhline(0,color=theme['text'],lw=.8)
        ax.legend(frameon=False,loc='upper left',ncol=len(periods),fontsize=10); footer=context['footer']
    fig.text(.045,.045,footer,fontsize=8.4,color=theme['text'],va='bottom')
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='neutral'); p.add_argument('--output',required=True); p.add_argument('--geometry'); p.add_argument('--dpi',type=int,default=200); args=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); d=pd.read_csv(root/'data.csv'); fig=render(d,cfg['THEME'][args.theme],cfg['CONTEXT']); fig.savefig(args.output,dpi=args.dpi); plt.close(fig)
    if args.geometry: geometry(d,cfg['CONTEXT']).to_csv(args.geometry,index=False)

if __name__=='__main__': main()
