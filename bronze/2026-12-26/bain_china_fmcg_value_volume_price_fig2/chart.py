import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.lines import Line2D


def render(data, theme, context):
    c, t = context, theme
    fig = plt.figure(figsize=c['figsize'], facecolor='white')
    fig.text(.05,.94,c['title'],fontsize=17,weight='bold',va='top')
    fig.text(.05,.865,c['subtitle'],fontsize=10,va='top')
    fig.text(.05,.045,c['footnote'],fontsize=8,color='#555555',va='bottom',wrap=True)
    colors=t['colors']
    if c['type']=='buyer_mix':
        ax=fig.add_axes([.31,.19,.48,.60]); bottom=np.zeros(2)
        periods=c['periods']; columns=c['columns']; d=data.set_index('category').loc[c['categories']]
        vals=d[columns].to_numpy(float); norm=vals/vals.sum(axis=0)*100
        for i in reversed(range(len(d))):
            h=norm[i]; ax.bar([0,1],h,bottom=bottom,width=.55,color=colors[i])
            for j,v in enumerate(vals[i]):
                ax.text(j,bottom[j]+h[j]/2,f'{v:g}',ha='center',va='center',fontsize=9,color='white' if i<2 else '#222222')
            bottom+=h
        mid=(np.cumsum(norm[:,1][::-1])[::-1]-norm[:,1]/2)/100
        yy=.19+.60*mid
        for i in range(len(yy)-2,-1,-1): yy[i]=max(yy[i],yy[i+1]+.085)
        for i,label in enumerate(d.index):
            y=yy[i]; fig.text(.055,y,label,fontsize=10,va='center',color='#222222')
            fig.add_artist(Line2D([.05,.05],[y-.035,y+.035],transform=fig.transFigure,lw=4,color=colors[i]))
            delta=vals[i,1]-vals[i,0]; fig.text(.88,y,f'{delta:+g}',ha='center',va='center',fontsize=11,color='white' if i<2 else '#222222',bbox=dict(boxstyle='circle,pad=.55',fc=colors[i],ec='none'))
        fig.text(.88,.82,'Change (pp)',ha='center',fontsize=10)
        ax.set(ylim=(0,100),xlim=(-.5,1.5),xticks=[0,1],xticklabels=periods,yticks=[])
        ax.tick_params(axis='x',length=0); ax.spines[['top','right','left']].set_visible(False)
    elif c['type']=='hourly_revenue':
        ax=fig.add_axes([.05,.25,.65,.48]); d=data.sort_values('year'); x=np.arange(len(d)); v=d.revenue.to_numpy(float)
        ax.axvspan(c['shade'][0]-.45,c['shade'][1]+.45,color=t['shade'],zorder=0)
        ax.bar(x,v,color=colors[0],width=.78)
        for i,z in enumerate(v): ax.text(i,z+.045,f'{z:.2f}',ha='center',fontsize=9,weight='bold')
        for start,end in c['growth_spans']:
            rate=(v[end]/v[start])**(1/(int(d.year.iloc[end])-int(d.year.iloc[start])))-1
            y=max(v[start:end+1])+.43
            ax.annotate('',xy=(end,v[end]+.17),xytext=(end,y),arrowprops=dict(arrowstyle='->',color='#555555',lw=.8))
            ax.plot([start,start,end],[v[start]+.17,y,y],color='#555555',lw=.8)
            ax.text((start+end)/2,y,f'{rate:+.0%}',ha='center',va='center',color='white',fontsize=9,bbox=dict(boxstyle='round,pad=.3',fc=colors[1],ec='none'))
        ax.set(xlim=(-.5,len(d)-.5),ylim=(0,max(v)+.63),xticks=x,xticklabels=[str(y)+('E' if s=='forecast' else '') for y,s in zip(d.year,d.status)],yticks=[])
        ax.tick_params(axis='x',length=0,labelsize=9); ax.spines[['left','right','top','bottom']].set_visible(False)
        fig.text(.05,.185,'US inflation rate (%)',fontsize=9,weight='bold')
        for i,z in enumerate(d.inflation):
            px=fig.transFigure.inverted().transform(ax.transData.transform((i,0)))[0]; fig.text(px,.145,f'{z:g}',fontsize=9,ha='center',bbox=dict(boxstyle='round,pad=.25',fc=t['shade'],ec='none'))
        peak=int(np.argmax(v)); change=(v[-1]/v[peak]-1)*100
        note=c['annotation'].format(latest=str(d.year.iloc[-1])+('E' if d.status.iloc[-1]=='forecast' else ''),peak=d.year.iloc[peak],change=abs(change),direction='below' if change<0 else 'above')
        fig.text(.72,.73,note,va='top',fontsize=10,linespacing=1.5,bbox=dict(boxstyle='round,pad=.7',fc=t['callout'],ec='none'))
    elif c['type']=='value_volume_price':
        axs=fig.subplots(1,3); fig.subplots_adjust(left=.055,right=.96,bottom=.26,top=.75,wspace=.10)
        d=data.set_index('period').loc[c['periods']]; x=np.arange(len(d)); width=.80
        for k,(ax,col) in enumerate(zip(axs,c['columns'])):
            v=d[col].to_numpy(float); ax.bar(x,v,color=colors,width=width)
            for i,z in enumerate(v): ax.text(i,z+(.18 if z>0 else -.18),f'{z:.1f}',ha='center',va='bottom' if z>0 else 'top',fontsize=10)
            if col=='asp':
                for i,z in enumerate(d.cpi): ax.hlines(z,i-width/2,i+width/2,color='#202020',lw=1.6)
            ax.axhline(0,color='#222222',lw=.8); ax.set_ylim(c['ylim']); ax.set_xlim(-.5,len(d)-.5); ax.set_xticks([]); ax.set_yticks([])
            ax.set_title(c['panel_titles'][k],loc='left',fontsize=12,weight='bold',pad=9)
            ax.spines[['left','top','bottom']].set_visible(False); ax.spines['right'].set_visible(k<2); ax.spines['right'].set_color('#cccccc')
        handles=[Patch(facecolor=color,label=label) for color,label in zip(colors,c['periods'])]+[Line2D([0],[0],color='#222222',label='CPI (estimated)')]
        fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.155),ncol=3,frameon=False,fontsize=9)
    else: raise ValueError(c['type'])
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='neutral'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/'config.json').read_text()); d=pd.read_csv(root/'data.csv')
    fig=render(d,cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)

if __name__=='__main__': main()
