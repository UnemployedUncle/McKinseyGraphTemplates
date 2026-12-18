import argparse, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def render(data, theme, context):
    c, t = context, theme
    fig = plt.figure(figsize=c['figsize'], facecolor='white')
    fig.text(.025,.96,c['title'],fontsize=15,weight='bold',color=t['ink'],va='top')
    fig.text(.025,.885,c['subtitle'],fontsize=10,color=t['ink'])
    colors=t['colors']
    def axis(rect):
        a=fig.add_axes(rect)
        for s in a.spines.values(): s.set_visible(False)
        a.tick_params(length=0,labelsize=9,colors=t['ink'])
        return a
    if c['type']=='value_chain':
        p=data.pivot(index='category',columns='metric',values='value').loc[data.category.unique()]
        x=np.arange(len(p)); labels=p.index.tolist()
        a=axis([.16,.34,.81,.23]); bars=a.bar(x,p['ep_index'],color=colors[0],width=.75)
        a.set_ylim(0,max(p.ep_index)*1.25); a.set_xlim(-.5,len(x)-.5); a.set_xticks([]); a.set_yticks([]); a.axhline(0,color=t['ink'],lw=.8)
        a.bar_label(bars,fmt='%g',padding=3,fontsize=11)
        fig.text(.025,.61,'Example companies',fontsize=8,va='center')
        fig.text(.025,.45,c['metric_labels'][0],fontsize=9,va='center')
        for j,(metric,y) in enumerate([('ep_change',.265),('ebita_margin',.145)]):
            fig.text(.025,y,c['metric_labels'][j+1],fontsize=9,va='center')
            for i,v in enumerate(p[metric]): fig.text(.16+.81*(i+.5)/len(x),y,f'{v:g}%',ha='center',va='center',fontsize=12,weight='bold',color=colors[0])
        for i,(label,row) in enumerate(p.iterrows()):
            left=.16+.81*i/len(x); w=.81/len(x)
            fig.add_artist(plt.Polygon([(left,.65),(left+w-.013,.65),(left+w,.71),(left+w-.013,.77),(left,.77),(left+.009,.71)],transform=fig.transFigure,color=colors[0 if i==0 else 1]))
            fig.text(left+w/2,.718,label,ha='center',va='center',fontsize=9,color='white')
            fig.text(left+w/2,.672,f"n = {row['sample']:g}",ha='center',fontsize=8,color='white')
            fig.text(left+w/2,.61,c['examples'][label],ha='center',va='center',fontsize=8)
        fig.text(.16,.80,c['group_labels'][0],color=colors[0],weight='bold');fig.text(.16+.81/len(x),.80,c['group_labels'][1],color=colors[1],weight='bold')
    elif c['type']=='adoption_panels':
        left=data[data.panel=='year']; right=data[data.panel!='year']; a=axis([.05,.22,.27,.54]); x=np.arange(len(left))
        b=a.bar(x,left.value,width=.58,color=colors[:len(left)]); a.set_ylim(0,max(left.value)*1.23); a.set_xticks(x,left.category); a.set_yticks([]); a.bar_label(b,fmt='%g',padding=4,fontsize=11,weight='bold')
        if len(left)==2 and left.value.iloc[0]>0:
            a.plot([.29,.71],left.value,ls=':',color=t['ink']);a.text(.5,left.value.mean(),f'{left.value.iloc[1]/left.value.iloc[0]:.0f}x',ha='center',bbox=dict(facecolor='white',edgecolor='none'))
        fig.text(.05,.80,c['panel_labels'][0],color=colors[1],weight='bold')
        a=axis([.56,.18,.40,.60]); pos=[]; y=0
        for group,g in right.groupby('panel',sort=False):
            fig.text(.39,.18+.60*(1-(y+.5)/(len(right)+2)),group.upper(),fontsize=9,weight='bold',color=t['ink'])
            for _,r in g.iterrows():
                pos.append((y,r.category,r.value));y+=1
            y+=1
        for yy,n,v in pos:
            a.barh(yy,v,color=colors[2],height=.57);a.text(v+.8,yy,f'{v:g}',va='center',fontsize=10,weight='bold')
        fig.add_artist(plt.Line2D([.345,.345],[.16,.79],transform=fig.transFigure,color='#cccccc',ls=':',lw=.9))
        a.set_ylim(y-.5,-1);a.set_xlim(0,max(right.value)*1.18);a.set_yticks([p[0] for p in pos],[p[1] for p in pos]);a.set_xticks([])
        baseline=left.value.iloc[-1];a.axvline(baseline,color='#a0a0a0',ls=':',lw=1);a.text(baseline,-.65,f'All: {baseline:g}%',fontsize=8,ha='center')
    elif c['type']=='stacked_share':
        p=data.pivot(index='category',columns='metric',values='value').loc[data.category.unique(),data.metric.unique()]; a=axis([.13,.15,.86,.50]); y=np.arange(len(p));left=np.zeros(len(p))
        for i,k in enumerate(p):
            v=p[k].to_numpy(); width=v/p.sum(axis=1).to_numpy()*100
            b=a.barh(y,width,left=left,height=.74,color=colors[i],edgecolor='white',linewidth=.5,label=k)
            for yy,l,w,n in zip(y,left,width,v): a.text(l+w-0.7,yy,f'{n:g}%',ha='right',va='center',fontsize=11,weight='bold',color=t['label_colors'][i])
            left+=width
        a.set_xlim(0,100);a.set_yticks(y,p.index);a.set_xticks([]);a.invert_yaxis();a.legend(loc='lower left',bbox_to_anchor=(-.15,1.18),ncol=3,frameon=False,fontsize=9,handlelength=1,columnspacing=.8)
    else: raise ValueError('Unknown chart type')
    fig.text(.025,.035,c['footnote'],fontsize=7,color='#666666')
    return fig


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--theme',choices=['source','neutral'],default='source');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200);a=p.parse_args();root=Path(__file__).parent
    cfg=json.loads((root/'config.json').read_text());fig=render(pd.read_csv(root/'data.csv'),cfg['THEME'][a.theme],cfg['CONTEXT']);fig.savefig(a.output,dpi=a.dpi);plt.close(fig)
