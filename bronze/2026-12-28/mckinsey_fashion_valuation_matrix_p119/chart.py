import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Polygon

def display(v,c):
    return v-c['break_skip'] if c['break_skip'] and v>c['break_at']+c['break_skip'] else v

def cell_color(v,t,threshold):
    if v<=0:return t['negative'] if v<=-threshold else t['negative_light']
    return t['positive'] if v>=threshold else t['positive_light'] if v>=threshold/2 else t['positive_mid']

def render(data,theme,context):
    c,t=dict(context),theme;d=data.sort_values('tsr_pct',ascending=False,kind='stable');n=len(d)
    if d.tsr_pct.between(c['break_at'],c['break_at']+c['break_skip'],inclusive='right').any():c['break_skip']=0
    fig,ax=plt.subplots(figsize=t['figsize']);fig.subplots_adjust(left=.045,right=.98,top=.78,bottom=.09)
    ax.set(xlim=(0,10),ylim=(-.5,n+.55));ax.axis('off');ax.invert_yaxis()
    fig.text(.045,.94,c['title'],fontsize=19,weight='bold',color=t['text']);fig.text(.045,.88,c['subtitle'],fontsize=11,color=t['text'])
    centers=[.05,2.57,4.32,5.95,7.58,9.2];zero=2.36;scale=1.18/max(40,max(abs(d.tsr_pct.map(lambda v:display(v,c)))))
    for x,h in zip(centers,c['headers']):ax.text(x,-.72,h,ha='left' if x==.05 else 'center',va='bottom',fontsize=10,clip_on=False)
    ax.axvline(zero,ymin=.11,ymax=.96,color=t['text'],lw=.9)
    for i,r in enumerate(d.itertuples()):
        ax.hlines(i+.48,0,10,color=t['line'],lw=.65);ax.text(.05,i,r.segment.replace(' fashion','\n fashion') if len(r.segment)>23 else r.segment,va='center',fontsize=10)
        v=r.tsr_pct;w=display(v,c)*scale;ax.add_patch(Rectangle((zero+min(w,0),i-.36),abs(w),.72,color=t['positive'] if v>=0 else t['negative'],lw=0))
        ax.text(zero+w/2,i,f'{v:g}%',ha='center',va='center',fontsize=10,color='white' if v>0 else t['text'])
        if c['break_skip'] and v>c['break_at']+c['break_skip']:
            x=zero+c['break_at']*scale;ax.add_patch(Polygon([(x-.07,i+.4),(x+.04,i+.4),(x+.22,i-.4),(x+.11,i-.4)],closed=True,facecolor='white',edgecolor=t['text'],lw=.7))
        for j,(val,suffix) in enumerate(zip([r.revenue_cagr_pct,r.ebita_change_pp,r.roic_change_pp],['%','pp','pp'])):
            x=centers[2+j];ax.add_patch(Rectangle((x-.72,i-.36),1.44,.72,color=cell_color(val,t,c['thresholds'][j]),lw=0));ax.text(x,i,f'{val:+.1f}{suffix}' if val else f'0.0{suffix}',ha='center',va='center',fontsize=11)
        ax.text(centers[5],i-.1,f'{r.multiple_change:+.1f}',ha='center',va='center',fontsize=13);ax.text(centers[5],i+.20,f'{r.multiple_latest_change:+.1f} | 2026 vs 2025',ha='center',va='center',fontsize=9,color='#777777')
    fig.text(.045,.035,'Source: McKinsey analysis | Break: compressed positive TSR; labels retain original values. Color bands approximate source.',fontsize=9,color='#555555')
    return fig

if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='neutral');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);a=p.parse_args()
    root=Path(__file__).resolve().parent;cfg=json.loads((root/'config.json').read_text());fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']);fig.savefig(a.output,dpi=a.dpi);plt.close(fig)
