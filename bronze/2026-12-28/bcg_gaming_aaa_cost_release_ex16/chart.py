import pandas as pd
import matplotlib.pyplot as plt

def render(data,theme,context):
    d=data.sort_values('year');t,c=theme,context;fig,ax=plt.subplots(figsize=t['figsize']);fig.subplots_adjust(left=.10,right=.89,top=.75,bottom=.23);b=ax.twinx()
    for (lo,hi,name),color in zip(c['generations'],t['bands']):
        ax.axvspan(lo-.48,hi+.48,color=color,zorder=0);ax.text((lo+hi)/2,.96,name,transform=ax.get_xaxis_transform(),ha='center',va='top',fontsize=10,weight='bold')
    ax.plot(d.year,d.release_count,'o-',color=t['release'],ms=4,lw=1.5,label='Releases');b.plot(d.year,d.budget_usd_m,'o-',color=t['budget'],ms=4,lw=1.5,label='Budget/title')
    for r in d.itertuples():
        if r.release_provenance=='reported':ax.annotate(f'{r.release_count:g}',(r.year,r.release_count),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9)
        if r.budget_provenance=='reported':b.annotate(f'${r.budget_usd_m:g}',(r.year,r.budget_usd_m),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9,color=t['budget'])
    for i,r in enumerate(d.itertuples()):
        if i and pd.notna(r.scenario_budget_usd_m):
            prev=d.iloc[i-1];b.plot([prev.year,r.year],[prev.budget_usd_m,r.scenario_budget_usd_m],'--',color=t['budget'],lw=1.4,label='Including GTA VI');b.annotate(f'${r.scenario_budget_usd_m:g}',(r.year,r.scenario_budget_usd_m),xytext=(-4,6),textcoords='offset points',ha='right',fontsize=10)
    ax.set_ylim(0,max(66,d.release_count.max()*1.2));b.set_ylim(0,max(260,d.budget_usd_m.max()*1.2,d.scenario_budget_usd_m.fillna(0).max()*1.12));ax.set_yticks([0,30,60] if ax.get_ylim()[1]<=70 else ax.get_yticks());ax.set_xlim(d.year.min()-.5,d.year.max()+.5);ax.set_xticks([y for y in d.year if y%5==0]+[int(d.year.max())]);ax.set_ylabel('Releases per year',color=t['release']);b.set_ylabel('USD million per title',color=t['budget']);ax.tick_params(axis='y',labelcolor=t['release']);b.tick_params(axis='y',labelcolor=t['budget'])
    for a in [ax,b]:a.spines['top'].set_visible(False)
    handles,labels=ax.get_legend_handles_labels();h,l=b.get_legend_handles_labels();ax.legend(handles+h,labels+l,loc='upper center',bbox_to_anchor=(.5,-.14),ncol=3,frameon=False,fontsize=9)
    fig.text(.1,.93,c['title'],fontsize=19,weight='bold');fig.text(.1,.86,c['subtitle'],fontsize=11);fig.text(.1,.03,'Source: BCG analysis | Unlabelled markers are digitized estimates; 2026 estimated.',fontsize=9,color='#555555');return fig

if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='neutral');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);a=p.parse_args()
    root=Path(__file__).resolve().parent;cfg=json.loads((root/'config.json').read_text());fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']);fig.savefig(a.output,dpi=a.dpi);plt.close(fig)
