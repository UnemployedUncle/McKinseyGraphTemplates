import argparse
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def number(row,key):
    v=row.get(key,'');return float(v) if v not in ('',None) else None


def render(data,theme,context):
    rows=sorted(data,key=lambda r:int(r['order']))
    fig,ax=plt.subplots(figsize=theme['figsize']);fig.subplots_adjust(**theme['margins'])
    c=theme['colors']; fs=theme['font_size']; w=theme['bar_width']; prev=0; ends=[]; starts=[]
    panels=context['panels']; groups={p:[] for p in panels}
    for i,r in enumerate(rows): groups[r['panel']].append(i)
    maxv=max([number(r,'high') or number(r,'value') or 0 for r in rows]+[1])
    for panel,ix in groups.items():
        if not ix: continue
        ax.axvspan(min(ix)-.48,max(ix)+.48,ymin=0,ymax=.91,color=c['panel'],zorder=0)
        ax.text((min(ix)+max(ix))/2,1.012,panels[panel],ha='center',va='bottom',transform=ax.get_xaxis_transform(),fontsize=fs,fontweight='bold')
    for i,r in enumerate(rows):
        kind=r['kind'];v=number(r,'value');hi=number(r,'high');pos=number(r,'positive');neg=number(r,'negative'); start=prev
        if kind=='total':
            ax.bar(i,v,width=w,color=c['total'],zorder=3); end=v
            ax.text(i,v+.45,f'{v:.1f}',ha='center',va='bottom',fontsize=fs,fontweight='bold')
        elif kind=='range_total':
            ax.bar(i,v,width=w,color=c['total'],zorder=3);ax.bar(i,hi-v,bottom=v,width=w,color=c['total'],alpha=.43,zorder=3);end=hi
            ax.text(i,hi+.5,f'{v:g}–{hi:g}',ha='center',fontsize=fs,fontweight='bold')
        elif kind=='range_change':
            ax.bar(i,hi-v,bottom=prev+v,width=w,color=c['gain'],alpha=.35,zorder=3);end=prev+hi
            ax.text(i,prev+(v+hi)/2,f'+{v:g}–{hi:g}',ha='center',va='center',fontsize=fs,fontweight='bold')
        elif kind=='gross_change':
            ax.bar(i,pos,bottom=prev,width=w,color=c['gain'],zorder=3)
            ax.bar(i,abs(neg),bottom=prev+neg,width=w,color=c['loss'],zorder=3)
            end=prev+v
            ax.text(i,prev+pos/2,f'{pos:+.1f}',ha='center',va='center',fontsize=fs)
            ax.text(i,prev+neg/2,f'{neg:+.1f}',ha='center',va='center',fontsize=fs)
            ax.text(i,prev+pos+.65,f'{v:+.1f}',ha='center',fontsize=fs,fontweight='bold')
        else:
            end=prev+v; color=c['gain'] if v>=0 else c['loss']
            if kind=='baseline_component': color=c['total']
            ax.bar(i,abs(v),bottom=min(prev,end),width=w,color=color,zorder=3)
            label=f'{v:.1f}' if kind=='baseline_component' else f'{v:+.1f}'
            if kind=='baseline_component': ax.text(i,end+.4,label,ha='center',fontsize=fs,fontweight='bold')
            else: ax.text(i,(prev+end)/2,label,ha='center',va='center',fontsize=fs,fontweight='bold')
        if i and kind not in ('total','range_total'):
            ax.plot([i-1+w/2,i-w/2],[start,start],color=c['connector'],lw=.8,zorder=2)
        if i and kind in ('total','range_total'):
            ax.plot([i-1+w/2,i-w/2],[v,v],color=c['connector'],lw=.8,zorder=2)
        prev=end;ends.append(end);starts.append(start)
    # Publication-reported net scenario changes, explicitly not recalculated from rounded totals.
    for a in context.get('brackets',[]):
        i=next(i for i,r in enumerate(rows) if r['category']==a['from']);j=next(i for i,r in enumerate(rows) if r['category']==a['to'])
        y=max(ends[i:j+1])+a['offset'];col=c[a['color']]
        ax.plot([i,i,j,j],[ends[i]+.8,y,y,ends[j]+.8],color=col,lw=1,zorder=1)
        ax.text((i+j)/2,y,a['label'],ha='center',va='center',fontsize=fs,fontweight='bold',bbox=dict(boxstyle='round,pad=.25',fc=col,ec='none',alpha=.75))
    ax.set_xlim(-.55,len(rows)-.45);ax.set_ylim(0,max(maxv+10,max(ends)+10));ax.set_yticks([])
    ax.set_xticks(range(len(rows)),[context['labels'].get(r['category'],r['category']) for r in rows],fontsize=theme['tick_size']);ax.tick_params(axis='x',length=0,pad=4)
    for spine in ax.spines.values(): spine.set_visible(False)
    fig.text(theme['title_x'],.97,context['title'],va='top',fontsize=theme['title_size'],fontweight='bold',color=c['text'])
    fig.text(theme['title_x'],.91,context['subtitle'],va='top',fontsize=fs+1,color=c['text'])
    ax.text(-.35,-.21,context['footer_label'],transform=ax.get_xaxis_transform(),ha='left',va='center',fontsize=fs,fontweight='bold')
    for p,ix in groups.items():
        if p not in context['relocation_mva']: continue
        v=context['relocation_mva'][p]; ax.text((min(ix)+max(ix))/2,-.21,f'{v:+,g}',transform=ax.get_xaxis_transform(),ha='center',va='center',fontsize=fs,fontweight='bold',bbox=dict(boxstyle='round,pad=.28',fc=c['gain'] if v>=0 else c['loss'],ec='none'))
    fig.text(theme['title_x'],.018,context['note'],ha='left',va='bottom',fontsize=theme['note_size'],color=c['text'])
    return fig


def main():
    p=argparse.ArgumentParser();p.add_argument('--data',default='data.csv');p.add_argument('--config',default='config.json');p.add_argument('--theme',choices=['source','neutral'],default='source');p.add_argument('--output',required=True);p.add_argument('--dpi',type=int,default=200)
    a=p.parse_args();cfg=json.loads(Path(a.config).read_text());
    with open(a.data,newline='',encoding='utf-8') as f: data=list(csv.DictReader(f))
    fig=render(data,cfg['THEME'][a.theme],cfg['CONTEXT']);Path(a.output).parent.mkdir(parents=True,exist_ok=True);fig.savefig(a.output,dpi=a.dpi,facecolor='white');plt.close(fig)
if __name__=='__main__':main()
