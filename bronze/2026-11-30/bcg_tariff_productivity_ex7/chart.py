from pathlib import Path
import argparse, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
BASE = Path(__file__).resolve().parent
CONFIG = json.loads((BASE / 'config.json').read_text())
THEME, CONTEXT = CONFIG['THEME'], CONFIG['CONTEXT']

def render(data, theme, context):
    c,t=context,theme
    data=data.sort_values('order')
    assert not data.duplicated(['order']).any()
    x=np.arange(len(data)); a=data['no_tariffs'].to_numpy(); b=data['high_tariffs'].to_numpy()
    fig,ax=plt.subplots(figsize=t['figsize']); fig.subplots_adjust(**t['margins'])
    fig.text(.035,.95,c['title'],fontsize=t['title_size'],fontweight='medium',va='top')
    fig.text(.035,.89,c['subtitle'],fontsize=t['font_size'],va='top')
    for y,color,label in zip([a,b],t['colors'],c['series_labels']):
        ax.plot(x,y,marker='o',ms=3,lw=1.7,color=color,label=label)
    span=max(np.max([a,b])-min(np.min([a,b]),0),1)
    for i,(v,w) in enumerate(zip(a,b)):
        if i==0 and v==w:
            ax.annotate(f'{v:,.0f}',(i,v),xytext=(-8,4),textcoords='offset points',ha='right',fontsize=t['font_size'])
        else:
            ax.annotate(f'{v:,.0f}',(i,v),xytext=(0,-13 if v<w else 6),textcoords='offset points',ha='center',fontsize=t['font_size'])
            ax.annotate(f'{w:,.0f}',(i,w),xytext=(0,6 if w>v else -13),textcoords='offset points',ha='center',fontsize=t['font_size'])
    for i in c['delta_indices']:
        v,w=a[i],b[i]; ax.annotate('',(i+.05,w),(i+.05,v),arrowprops={'arrowstyle':'<->','color':t['note_color'],'lw':.75})
        ax.text(i+.12,(v+w)/2,f'{w-v:+,.0f}',va='center',fontsize=t['font_size']-1,color=t['note_color'])
    ax.set_xlim(-.25,len(x)-.55); ax.set_ylim(c.get('y_min',min(a.min(),b.min())*.65),max(a.max(),b.max())+c.get('y_headroom',400))
    ax.set_xticks(x,data['category'],fontsize=t['font_size']); ax.set_yticks([]); ax.tick_params(length=0)
    for s in ['right','top']: ax.spines[s].set_visible(False)
    ax.spines['left'].set_color('#b4b8b5'); ax.spines['bottom'].set_color('#b4b8b5')
    ax.set_xlabel(c['xlabel'],loc='right',fontsize=t['font_size']); ax.set_title(c['ylabel'],loc='left',fontsize=t['font_size']-1,pad=10)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.24),ncol=2,frameon=False,fontsize=t['font_size'])
    for j,item in enumerate(c['callouts']):
        idx=item['index']; ax.text(idx,-.19,str(j+1),transform=ax.get_xaxis_transform(),ha='center',va='center',fontsize=9,bbox={'boxstyle':'circle,pad=.27','fc':t['highlight'],'ec':'none'})
        fig.text(.69,.77-j*.155,str(j+1),fontsize=10,bbox={'boxstyle':'circle,pad=.25','fc':t['highlight'],'ec':'none'},va='top')
        fig.text(.735,.77-j*.155,item['title'],fontsize=t['font_size'],weight='bold',va='top')
        fig.text(.735,.725-j*.155,item['body'].format(delta=b[idx]-a[idx],abs_delta=abs(b[idx]-a[idx])),fontsize=t['font_size']-1,va='top',linespacing=1.25)
    fig.text(.035,.035,c['source_note'],fontsize=8,color=t['note_color'],va='bottom')
    return fig

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--data', type=Path, default=BASE / 'data.csv')
    p.add_argument('--config', type=Path, default=BASE / 'config.json')
    p.add_argument('--theme', choices=['source','neutral'], default='source')
    p.add_argument('--output', type=Path, default=Path('source.png'))
    p.add_argument('--dpi', type=int, default=200)
    a = p.parse_args()
    cfg = json.loads(a.config.read_text())
    fig = render(pd.read_csv(a.data), cfg['THEME'][a.theme], cfg['CONTEXT'])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.output, dpi=a.dpi, facecolor=fig.get_facecolor())
    plt.close(fig)

if __name__ == '__main__':
    main()
