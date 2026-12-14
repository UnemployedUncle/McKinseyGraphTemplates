import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def render(data, theme, context):
    d=data.copy(); c=context; t=theme
    fig,axs=plt.subplots(1,len(c['panels']),figsize=c['figsize'],squeeze=False,sharey=True)
    fig.patch.set_facecolor(t['background']); fig.subplots_adjust(**c['layout'])
    categories=d.loc[d.metric==c['panels'][0]['metric'],'category'].tolist()
    y=np.arange(len(categories))
    for i,(ax,p) in enumerate(zip(axs[0],c['panels'])):
        ax.set_facecolor(t['background']); ax.set_ylim(len(y)-.5,-.5)
        ax.set_xlim(0,p['max']); ax.set_yticks(y,labels=categories,fontsize=t['font_size'])
        ax.tick_params(axis='y',length=0,labelleft=i==0,pad=8); ax.set_xticks([])
        for s in ax.spines.values(): s.set_visible(False)
        a=d[d.metric==p['metric']].set_index('category').loc[categories].value.to_numpy(float)
        col=t['colors'][i]
        if p['kind']=='stack':
            b=d[d.metric==p['secondary']].set_index('category').loc[categories].value.to_numpy(float)
            ax.barh(y,a,color=col,height=.68); ax.barh(y,b,left=a,color=t['secondary'],height=.68)
            for k,(v,w) in enumerate(zip(a,b)):
                ax.text(v/2,k,f'{v:g}%',ha='center',va='center',color='white',weight='bold',fontsize=t['font_size'])
                ax.text(v+w/2,k,f'{w:g}%',ha='center',va='center',color=t['text'],weight='bold',fontsize=t['font_size'])
            ref=d.loc[d.metric==p['reference_metric'],'value'].item()
            ax.axvline(ref,color=t['text'],linestyle=':',lw=1.2,zorder=0)
            ax.text(ref,-.78,f'{ref:g}%\n{p["reference_label"]}',ha='left',va='bottom',fontsize=t['font_size'],clip_on=False)
            from matplotlib.patches import Patch
            ax.legend([Patch(color=col),Patch(color=t['secondary'])],p['legend'],loc='lower left',bbox_to_anchor=(0,1.13),frameon=False,ncol=2,fontsize=t['font_size'])
        elif p['kind']=='dot':
            ax.hlines(y,0,p['max'],color=t['rule'],lw=.8); ax.scatter(a,y,s=66,color=col,zorder=3)
            for k,v in enumerate(a): ax.text(v,k-.22,f'{v:g}',ha='center',va='bottom',fontsize=t['font_size'],weight='bold')
            for x in (0,p['max']): ax.text(x,-.54,str(x),ha='center',va='bottom',fontsize=t['font_size']-2,color=t['text'])
        else:
            ax.barh(y,a,color=col,height=.56); ax.axvline(0,color=t['text'],lw=.8)
            for k,v in enumerate(a): ax.text(v+p['max']*.015,k,f'{v:g}',va='center',fontsize=t['font_size'],color=t['text'])
        if p.get('rules'):
            for k in y[:-1]: ax.axhline(k+.5,color=t['rule'],lw=.65,zorder=0)
        if i>0:
            ax.spines['left'].set_visible(True); ax.spines['left'].set_color(t['rule']); ax.spines['left'].set_linestyle(':')
        if p.get('title'): ax.set_title(p['title'],fontsize=t['font_size'],loc='left',pad=20,weight='medium')
        if i==0 and c.get('groups'):
            for g in c['groups']:
                k=categories.index(g['first']); ax.text(-.04,k-.48,g['label'],transform=ax.get_yaxis_transform(),ha='right',va='bottom',fontsize=t['font_size']-1,weight='bold',color=t['text'],clip_on=False,bbox=dict(facecolor='#edf2ee',edgecolor='none',pad=2))
    fig.text(.04,.97,c['title'],fontsize=t['title_size'],weight='medium',va='top',color=t['text'])
    fig.text(.04,.035,c['footnote'],fontsize=t['font_size']-2,va='bottom',color=t['text'])
    return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='neutral'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); data=pd.read_csv(root/'data.csv')
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
if __name__=='__main__': main()
