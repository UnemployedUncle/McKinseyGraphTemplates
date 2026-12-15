import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def render(data, theme, context):
    c=context; t=theme
    fig, ax=plt.subplots(figsize=c['size'])
    fig.subplots_adjust(**c['layout'])
    fig.text(c['layout']['left'],.94,c['title'],fontsize=15,fontweight='bold')
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(axis='both',length=0,labelsize=10)
    x=np.arange(len(data)); ax.set_xticks(x,data['period'])
    if c['kind']=='index':
        v=(data['low']+data['high'])/2
        ax.bar(x,v,color=[t['colors'][int(z)] for z in data['forecast']],width=.72)
        for i,r in data.iterrows():
            ax.text(i,v.iloc[i]+2,r['index_label'],ha='center',fontsize=12)
            if pd.notna(r['yoy_label']): ax.text(i,123,r['yoy_label'],ha='center',va='center',bbox=dict(boxstyle='round,pad=.48',fc=t['circle'],ec='none'),fontsize=11)
            ax.text(i,-28,r['margin_label'],ha='center',va='center',bbox=dict(boxstyle='round,pad=.55',fc=t['circle'],ec='none'),fontsize=10,clip_on=False)
            if r['forecast']: ax.text(i,v.iloc[i]/2,'Estimate',ha='center',va='center',rotation=90,color='#777777',fontsize=12)
        ax.set_ylim(0,141); ax.set_yticks([])
        ax.text(0,1.01,c['subtitle'],transform=ax.transAxes,fontsize=10)
        ax.text(0,.94,'Year-on-year economic profit change, %',transform=ax.transAxes,fontsize=10)
        ax.text(0,-.12,'EBITA margin, %',transform=ax.transAxes,fontsize=10)
    else:
        cols=c['columns']; vals=data[cols].to_numpy(float); norm=vals/vals.sum(axis=1)[:,None]*100
        bottom=np.zeros(len(data)); width=c['width']
        for j,col in enumerate(cols):
            ax.bar(x,norm[:,j],bottom=bottom,width=width,color=t['colors'][j],edgecolor='white',linewidth=.5,label=c['labels'][j])
            for i,v in enumerate(vals[:,j]):
                if v>=c['label_min']:
                    ax.text(i,bottom[i]+norm[i,j]/2,f'{v:g}'+c['suffix'],ha='center',va='center',fontsize=c['label_size'],color=t['text_colors'][j],fontweight='bold')
            bottom+=norm[:,j]
        ax.set_ylim(0,112); ax.set_xlim(-.55,len(data)-.45)
        if c.get('yticks'): ax.set_yticks([0,25,50,75,100],['0%','25%','50%','75%','100%'])
        else: ax.set_yticks([]); ax.axhline(100,color='#777777',ls='--',lw=.8)
        ax.text(0,1.01,c['subtitle'],transform=ax.transAxes,fontsize=10)
        handles,labels=ax.get_legend_handles_labels()
        if c.get('side_legend'):
            edges=np.r_[0,np.cumsum(c['group_sizes'])]; groups=list(zip(edges[:-1],edges[1:]))
            for i,(lab,change) in enumerate(zip(c['group_labels'],c['group_changes'])):
                start,end=groups[i]; y=1-i*.245
                ax.text(1.03,y,lab,transform=ax.transAxes,fontsize=9,fontweight='bold')
                ax.text(1.46,y-.045,change,transform=ax.transAxes,fontsize=9,ha='right',bbox=dict(boxstyle='round,pad=.25',fc='#EEEEEE',ec='none'))
                for k,j in enumerate(range(start,end)):
                    jj=len(cols)-1-j; yy=y-.06-.047*k
                    ax.text(1.03,yy,'■',color=t['colors'][jj],transform=ax.transAxes,fontsize=10)
                    ax.text(1.06,yy,c['labels'][jj],transform=ax.transAxes,fontsize=8)
            ax.text(.5,-.13,c['forecast_note'],transform=ax.transAxes,ha='center',fontsize=10)
        else:
            ax.legend(handles,labels,loc='lower left',bbox_to_anchor=(0,1.075),ncol=5,frameon=False,fontsize=9)
            for i,r in data.iterrows():
                ax.text(i,104,r['total_label'],ha='center',fontsize=13,fontweight='bold')
                ax.text(i,-13,r['overall_label'],ha='center',fontsize=10,clip_on=False)
    fig.text(.03,.025,c['footnote'],fontsize=9,color='#666666',wrap=True)
    return fig


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); data=pd.read_csv(root/'data.csv')
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)
