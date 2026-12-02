from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / 'config.json').read_text()) if (HERE / 'config.json').exists() else None
THEME = CFG['THEME'] if CFG else None
CONTEXT = CFG['CONTEXT'] if CFG else None

def validate(data, context):
    cols = context['value_columns']
    required = data[cols] if context['kind'] != 'workflow' else data.loc[data.panel=='outcome', cols]
    if data.empty or required.isna().any().any() or data[cols[0]].isna().any():
        raise ValueError('Missing observations')
    if not np.isfinite(required.to_numpy(float)).all() or not np.isfinite(data[cols[0]].to_numpy(float)).all():
        raise ValueError('Non-finite observations')
    if data['order'].duplicated().any():
        raise ValueError('Duplicate display order')
    if context['kind'] == 'sentiment':
        if not data[cols[:3]].ge(0).all().all() or not data[cols[:3]].sum(axis=1).eq(100).all():
            raise ValueError('Invalid response composition')
        if not (data[cols[0]]-data[cols[2]]).eq(data[cols[3]]).all():
            raise ValueError('Net sentiment does not reconcile')
    elif context['kind'] == 'waterfall':
        if not data[cols[0]].ge(0).all() or abs(data.iloc[:-1][cols[0]].sum()-data.iloc[-1][cols[0]]) > context['sum_tolerance']:
            raise ValueError('Components do not reconcile to reported total')
        if data.iloc[-1]['kind'] != 'total' or not data.iloc[:-1]['kind'].eq('component').all():
            raise ValueError('Expected components followed by total')
    elif context['kind'] == 'workflow':
        measured=data[cols].stack()
        if not measured.ge(0).all() or not measured.le(100).all():
            raise ValueError('Percent out of range')
        a=data[data.panel=='composition']; b=data[data.panel=='outcome']
        if not np.isclose(a[cols[0]].sum(),100) or len(b)!=2 or not np.allclose(b[cols[1]]+b[cols[2]],b[cols[0]]):
            raise ValueError('Workflow percentages do not reconcile')
    else:
        raise ValueError('Unknown chart kind')

def render(data, theme, context):
    d=data.sort_values('order').reset_index(drop=True)
    validate(d,context)
    c=theme['colors']; ink=theme['ink']; size=theme['size']; cols=context['value_columns']
    fig=plt.figure(figsize=size,facecolor=theme['background'])
    fig.text(*theme['title_xy'],context['title'],fontsize=theme['title_size'],fontfamily=theme['title_font'],color=ink,va='top',weight='bold')
    if context.get('subtitle'):
        fig.text(*theme['subtitle_xy'],context['subtitle'],fontsize=theme['label_size'],color=ink,va='top')
    if context['kind']=='sentiment':
        ax=fig.add_axes(theme['axes'][0]); ax.set_xlim(0,100); ax.set_ylim(-.65,len(d)-.35); ax.invert_yaxis()
        left=np.zeros(len(d)); y=np.arange(len(d)); h=theme['bar_width']
        for j,col in enumerate(cols[:3]):
            values=d[col].to_numpy(); ax.barh(y,values,left=left,height=h,color=c[j])
            for yy,xx,v in zip(y,left,values):
                if v>0: ax.text(xx+v/2,yy,f'{v:g}',ha='center',va='center',fontsize=theme['label_size'],color=ink)
            left+=values
        ax.set_yticks(y,d['category'],fontsize=theme['label_size']); ax.tick_params(length=0,pad=8); ax.set_xticks([])
        for xpos,label in zip([16,44,82],context['series_labels']): ax.text(xpos,-.8,label,ha='center',fontsize=theme['label_size'],color=ink)
        a2=fig.add_axes(theme['axes'][1],sharey=ax); a2.set_xlim(0,1); a2.axis('off')
        a2.scatter(np.full(len(d),.5),y,s=theme['circle_size'],color=c[3]);
        for yy,v in zip(y,d[cols[3]]): a2.text(.5,yy,f'{v:+g}',ha='center',va='center',fontsize=theme['label_size'],color=ink)
        a2.text(.5,-.8,context['net_label'],ha='center',va='bottom',fontsize=theme['label_size'])
        a3=fig.add_axes(theme['axes'][2],sharey=ax); a3.set_xlim(0,1); a3.axis('off')
        for yy,v in zip(y,d[cols[4]]): a3.text(.5,yy,f'{v:+g}',ha='center',va='center',fontsize=theme['label_size'],color=ink)
        a3.text(.5,-.8,context['change_label'],ha='center',va='bottom',fontsize=theme['label_size'])
        for sp in ax.spines.values(): sp.set_visible(False)
    elif context['kind']=='waterfall':
        ax=fig.add_axes(theme['axes'][0]); vals=d[cols[0]].to_numpy(); total=vals[-1]; x=np.arange(len(d)); bottoms=np.r_[0,np.cumsum(vals[:-1])[:-1],0]
        ax.bar(x,vals,bottom=bottoms,width=theme['bar_width'],color=[c[0]]*(len(d)-1)+[c[1]])
        for i,(v,b) in enumerate(zip(vals,bottoms)):
            label=f'{v:.2f}' if i==len(d)-1 else f'{v:.2f}\n({v/total:.0%})'
            ax.text(i,b+v+total*theme['label_offset'],label,ha='center',va='bottom',fontsize=theme['label_size'],color=ink)
        for i in range(len(d)-2): ax.plot([i+theme['bar_width']/2,i+1-theme['bar_width']/2],[bottoms[i]+vals[i]]*2,color=c[2],lw=.7,ls='--')
        ax.set_ylim(0,total*1.35); ax.set_xlim(-.65,len(d)-.35); ax.set_xticks(x,d.category,fontsize=theme['label_size']); ax.set_yticks([]); ax.tick_params(length=0,pad=8)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.axhline(0,color=c[2],lw=.8)
        for i,note in enumerate(context.get('notes',[])):
            fig.text(theme['notes_xy'][0],theme['notes_xy'][1]-i*theme['notes_step'],'•  '+note,fontsize=theme['note_size'],color=c[0],va='top')
    elif context['kind']=='workflow':
        a=d[d.panel=='composition']; b=d[d.panel=='outcome']; ax=fig.add_axes(theme['axes'][0]); ax2=fig.add_axes(theme['axes'][1]); left=0
        for j,(_,r) in enumerate(a.iterrows()):
            v=r[cols[0]]; ax.barh(0,v,left=left,color=c[j],height=.8,edgecolor='white',lw=1); ax.text(left+v/2,0,f'{v:g}%',color='white',ha='center',va='center',fontsize=theme['label_size']); left+=v
        ax.set_xlim(0,100); ax.set_ylim(-.42,.42); ax.set_yticks([]); ax.set_xticks(np.arange(0,101,10)); ax.xaxis.set_major_formatter(PercentFormatter(100)); ax.tick_params(length=0,labelsize=theme['label_size'])
        ax.set_title(context['composition_label'],loc='left',fontsize=theme['label_size'],color=ink,pad=6)
        fig.legend([Patch(facecolor=c[j]) for j in range(len(a))],a.category,loc='upper left',bbox_to_anchor=theme['legend_xy'][0],ncol=len(a),frameon=False,fontsize=theme['label_size'],handlelength=.8,columnspacing=.8)
        x=np.arange(len(b)); dark=b[cols[1]].to_numpy(); light=b[cols[2]].to_numpy(); totals=b[cols[0]].to_numpy()
        ax2.bar(x,dark,color=c[2],width=theme['bar_width'],edgecolor='white',linewidth=.6); ax2.bar(x,light,bottom=dark,color=c[3],width=theme['bar_width'],edgecolor='white',linewidth=.6)
        for i,v in enumerate(totals): ax2.text(i,v+1.2,f'{v:g}%',ha='center',fontsize=theme['label_size'],color=ink)
        ax2.set_ylim(0,max(totals)*1.18); ax2.set_xticks(x,b.category,fontsize=theme['label_size']); ax2.set_yticks([]); ax2.tick_params(length=0,pad=3)
        fig.legend([Patch(facecolor=c[3]),Patch(facecolor=c[2])],context['outcome_legend'],loc='upper left',bbox_to_anchor=theme['legend_xy'][1],ncol=2,frameon=False,fontsize=theme['label_size'],handlelength=.8,columnspacing=.8)
        for axt in (ax,ax2):
            for sp in axt.spines.values(): sp.set_visible(False)
            axt.spines['bottom'].set_visible(True);axt.spines['bottom'].set_color(ink)
    fig.text(*theme['foot_xy'],context['footnote'],fontsize=theme['foot_size'],color=theme['foot_color'],va='bottom')
    return fig

def main():
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,default=HERE/'data.csv');p.add_argument('--config',type=Path,default=HERE/'config.json');p.add_argument('--theme',choices=['source','neutral'],default='source');p.add_argument('--output',type=Path,required=True);p.add_argument('--dpi',type=int,default=200);a=p.parse_args();cfg=json.loads(a.config.read_text());fig=render(pd.read_csv(a.data),cfg['THEME'][a.theme],cfg['CONTEXT']);a.output.parent.mkdir(parents=True,exist_ok=True);fig.savefig(a.output,dpi=a.dpi,facecolor=fig.get_facecolor());plt.close(fig)
if __name__=='__main__': main()
