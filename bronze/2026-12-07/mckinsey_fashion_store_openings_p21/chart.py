import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Patch
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

def render(data, theme, context):
    c=context; t=theme; d=data.copy(); kind=c['kind']; fig,ax=plt.subplots(figsize=c['figsize']); fig.patch.set_facecolor(t['background']); ax.set_facecolor(t['background'])
    fig.subplots_adjust(**c['margins']); fig.text(.04,.96,c['title'],fontsize=17,weight='bold',color=t['text'],va='top'); fig.text(.04,.90,c['subtitle'],fontsize=10,color=t['text'],va='top'); fig.text(.04,.025,c['footer'],fontsize=8,color=t['muted'],va='bottom')
    if kind=='heatmap':
        d=d.sort_values('order'); fields=c['class_fields']; metrics=c['metric_fields']; n=len(d); ax.set_xlim(0,9.3); ax.set_ylim(n+.1,-1.35); ax.axis('off')
        for j,(field,label) in enumerate(zip(fields,c['class_labels'])):
            ax.text(2.5+j*1.05,-.58,label,ha='center',va='center',fontsize=10,weight='bold',color=t['text'])
        for j,label in enumerate(c['metric_labels']): ax.text(5.85+j*1.28,-.58,label,ha='center',va='center',fontsize=9,weight='bold',color=t['text'])
        for i,(_,r) in enumerate(d.iterrows()):
            ax.text(.02,i+.5,r['city'],va='center',fontsize=10,color=t['text']); ax.hlines(i+1,0,9.2,color=t['grid'],lw=.65)
            for j,f in enumerate(fields): ax.add_patch(Rectangle((2+j*1.05,i+.06),1,.88,facecolor=t['classes'][r[f]],edgecolor='none'))
            for j,(f,fmt) in enumerate(zip(metrics,c['metric_formats'])): ax.text(5.85+j*1.28,i+.5,format(r[f],fmt),ha='center',va='center',fontsize=11,color=t['text'])
        ax.legend(handles=[Patch(facecolor=t['classes'][k],label=v) for k,v in c['class_legend'].items()],loc='upper left',bbox_to_anchor=(0,-.015),ncol=3,frameon=False,fontsize=9)
    elif kind=='bar':
        d=d.sort_values('order'); y=np.arange(len(d)); values=d['value'].to_numpy(float); colors=[t['highlight'] if v=='focus' else t['residual'] if v=='residual' else t['primary'] for v in d['highlight']]; ax.barh(y,values,color=colors,height=.66); ax.set_yticks(y,d['category']); ax.invert_yaxis(); ax.set_xlim(0,max(c['xmax'],values.max()*1.13)); ax.xaxis.set_major_locator(MultipleLocator(c['tick_step'])); ax.set_xlabel(c['xlabel']); ax.grid(axis='x',color=t['grid'],lw=.7); ax.set_axisbelow(True)
        for i,v in enumerate(values): ax.text(v+.65,i,f'{v:.1f}',va='center',fontsize=11,color=t['text'])
        ax.legend(handles=[Patch(facecolor=t['highlight'],label=c['highlight_label'])],loc='upper left',bbox_to_anchor=(0,-.12),frameon=False,fontsize=9)
    elif kind=='capacity':
        p=d.pivot(index='year',columns='series',values='value').sort_index(); x=p.index.to_numpy(); bottom=np.zeros(len(p)); ax.axvspan(c['band'][0]-.5,c['band'][1]+.5,color=t['band'],zorder=0); [ax.axvline(v,color=t['muted'],ls=':',lw=1) for v in (c['band'][0]-.5,c['band'][1]+.5)]
        for k in c['stack']:
            v=p[k].to_numpy(float); ax.bar(x,v,bottom=bottom,width=.75,color=t['series'][k],label=c['labels'][k],zorder=3); bottom+=v
        ax.plot(x,p['demand'],marker='o',markersize=4,lw=2,color=t['line'],label=c['labels']['demand'],zorder=4)
        ax.set_xticks(x); ax.set_xlim(x.min()-.65,x.max()+.65); ax.set_ylim(0,max(c['ymax'],bottom.max()*1.12)); ax.yaxis.set_major_locator(MultipleLocator(c['tick_step'])); ax.set_ylabel(c['ylabel']); ax.grid(axis='y',color=t['grid'],lw=.65); ax.set_axisbelow(True); ax.text(np.mean(c['band']),c['ymax']*.94,c['band_label'],ha='center',va='center',fontsize=10,color=t['text']); ax.legend(loc='upper center',bbox_to_anchor=(.5,-.10),ncol=2,frameon=False,fontsize=9)
    else: raise ValueError(kind)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(colors=t['text'],length=0); return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument('--theme',choices=['source','neutral'],default='source'); p.add_argument('--output',required=True); p.add_argument('--dpi',type=int,default=200); p.add_argument('--data'); p.add_argument('--config'); a=p.parse_args(); base=Path(__file__).parent; cfg=json.loads(Path(a.config or base/'config.json').read_text()); d=pd.read_csv(a.data or base/'data.csv'); f=render(d,cfg['THEME'][a.theme],cfg['CONTEXT']); out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True); f.savefig(out,dpi=a.dpi); plt.close(f)
if __name__=='__main__': main()
