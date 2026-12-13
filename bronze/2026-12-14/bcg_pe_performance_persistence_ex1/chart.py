from pathlib import Path
import argparse, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def render(data, theme, context):
    c, t = context, theme
    with plt.rc_context({'font.family': 'DejaVu Sans', 'font.size': t['font_size'], 'text.color': t['ink'], 'axes.labelcolor': t['ink'], 'xtick.color': t['ink'], 'ytick.color': t['ink']}):
        fig, ax = plt.subplots(figsize=c['figsize'], facecolor=t['background'])
        ax.set_facecolor(t['background'])
        fig.subplots_adjust(**c['margins'])
        for spine in ax.spines.values():
            spine.set_visible(False)
        fig.text(.035, .96, c['title'], fontsize=t['font_size']+3, fontweight='bold', va='top')
        if c['subtitle']:
            fig.text(.035, .885, c['subtitle'], fontsize=t['font_size'], va='top')
        fig.text(.035, .025, c['source_note'], fontsize=t['font_size']-2, color=t['muted'], va='bottom')
        if c['kind']=='line':
            d=data[data['role']=='point'].sort_values('category')
            x=d.category.astype(int).to_numpy(); y=d.value.to_numpy()
            ax.plot(x,y,color=t['colors'][0],linewidth=1.8,label=c['legend_label'])
            for i,(xx,yy) in enumerate(zip(x,y)):
                ax.annotate(f'{yy:.1f}',(xx,yy),xytext=(0,7 if i!=1 else -13),textcoords='offset points',ha='center',fontsize=t['font_size']-1,fontweight='bold')
            ax.set(xlim=(x.min()-.28,x.max()+.28),ylim=c['ylim'],xticks=x,yticks=c['yticks'])
            ax.spines['bottom'].set_visible(True); ax.tick_params(length=0)
            ax.set_ylabel(c['unit'],loc='top',rotation=0,labelpad=12)
            for _,r in data[data['role']=='weighted_average'].iterrows():
                lo,hi=map(int,r.category.split('-')); mid=(lo+hi)/2
                ax.text(mid,c['ylim'][1]-1.0,f'{r.category.replace("-","–")} vintages',ha='center',va='center',bbox=dict(boxstyle='square,pad=.35',facecolor=t['band'],edgecolor='none'),fontsize=t['font_size']-1)
                ax.text(mid,c['ylim'][1]-6,f'{r.value:.1f}% weighted average probability\nof another top-quartile fund',ha='center',va='top',fontsize=t['font_size']-1)
            ax.legend(loc='upper center',bbox_to_anchor=(.5,-.11),frameon=False,fontsize=t['font_size']-2)
        else:
            cats=list(dict.fromkeys(data.category)); series=list(dict.fromkeys(data.series)); y=np.arange(len(cats))*c['group_spacing']; h=c['bar_height']
            for i,s in enumerate(series):
                d=data[data.series==s].set_index('category').loc[cats]
                pos=y+(i-(len(series)-1)/2)*h
                vals=d.value.to_numpy(); ax.barh(pos,vals,height=h*c['bar_fill'],color=t['colors'][i],label=s)
                for yy,v in zip(pos,vals):
                    ax.annotate((f'{v:+g}' if c['signed'] else f'{v:g}'),(v,yy),xytext=(4 if v>=0 else -4,0),textcoords='offset points',ha='left' if v>=0 else 'right',va='center',fontsize=t['font_size']-1)
            for yy in (y[:-1]+y[1:])/2:
                ax.axhline(yy,color=t['grid'],linewidth=.7,zorder=0)
            ax.axvline(0,color=t['ink'],linewidth=.9); ax.set_yticks(y,cats); ax.invert_yaxis(); ax.set_xlim(*c['xlim']); ax.set_xticks([]); ax.tick_params(axis='y',length=0,pad=9)
            handles, labels=ax.get_legend_handles_labels()
            fig.legend(handles,labels,loc='upper left',bbox_to_anchor=(.026,.84),ncol=len(series),frameon=False,fontsize=t['font_size']-1)
            if c['signed']:
                ax.text(.25,1.025,c['left_label'],transform=ax.transAxes,ha='center',fontweight='bold',fontsize=t['font_size']-1)
                ax.text(.75,1.025,c['right_label'],transform=ax.transAxes,ha='center',fontweight='bold',fontsize=t['font_size']-1)
        return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); a=p.parse_args()
    base=Path(__file__).resolve().parent; cfg=json.loads((base/'config.json').read_text()); data=pd.read_csv(base/'data.csv',keep_default_na=False)
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']); fig.savefig(a.output,dpi=a.dpi,facecolor=fig.get_facecolor()); plt.close(fig)

if __name__=='__main__': main()
