import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import pandas as pd


def render(data,theme,context):
    fig,ax=plt.subplots(figsize=theme["figsize"])
    fig.subplots_adjust(**theme["margins"])
    if context["chart_type"]=="treemap":
        # The area of each tile is value / total, not the growth multiple.
        total=data.value.sum()
        groups={k:data[data.group==k] for k in context["group_order"]}
        def tile(row,x,y,w,h):
            c=theme["colors"][row.group]
            ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor="white",linewidth=1.1))
            m=f"{row.multiple:g}x" if pd.notna(row.multiple) else ""
            color=theme["label_colors"][row.group]
            small=w<.15 or h<.13
            label=f"{row.label}\n{row.value:g} ({m})" if h<.13 else f"{row.label}\n{row.value:g}\n({m})"
            ax.text(x+.008,y+h-.018,label,va="top",ha="left",fontsize=8 if small else 10,color=color)
        s,o,j,r=[groups[k] for k in context["group_order"]]
        left=(s.value.sum()+o.value.sum()+j.value.sum())/total
        hs=s.value.sum()/total/left
        a,b,c,d=list(s.itertuples(index=False))
        w=a.value/total/hs; tile(a,0,1-hs,w,hs)
        rw=left-w; dh=d.value/total/rw; bh=hs-dh
        bw=b.value/total/bh; tile(b,w,1-bh,bw,bh); tile(c,w+bw,1-bh,rw-bw,bh); tile(d,w,1-hs,rw,dh)
        ow=o.value.sum()/total/(1-hs); tile(j.iloc[0],ow,0,left-ow,1-hs)
        a,b,c,d,e=list(o.itertuples(index=False)); ah=a.value/total/ow
        tile(a,0,1-hs-ah,ow,ah)
        h1=(b.value+c.value)/total/ow; w1=b.value/total/h1
        tile(b,0,1-hs-ah-h1,w1,h1); tile(c,w1,1-hs-ah-h1,ow-w1,h1)
        h2=(d.value+e.value)/total/ow; w2=d.value/total/h2
        tile(d,0,0,w2,h2); tile(e,w2,0,ow-w2,h2); tile(r.iloc[0],left,0,1-left,1)
        ax.set(xlim=(0,1),ylim=(0,1)); ax.axis("off")
        handles=[Rectangle((0,0),1,1,color=theme["colors"][k],label=k) for k in context["group_order"]]
        ax.legend(handles=handles,loc="lower right",bbox_to_anchor=(1,1.02),ncol=4,frameon=False,fontsize=9)
        ax.text(0,1.055,context["subtitle"],transform=ax.transAxes,fontsize=9)
    elif context["chart_type"]=="adoption_bar":
        vals=data.value.to_numpy(); positions=list(range(len(data)))
        bars=ax.barh(positions,vals,color=[theme["first"]]+[theme["other"]]*(len(data)-1),height=theme["height"])
        ax.bar_label(bars,labels=[f"{v:g}" for v in vals],padding=5,fontsize=11)
        ax.set_yticks(positions,data.label); ax.invert_yaxis(); ax.set_xlim(0,max(vals)*1.16); ax.set_xticks([])
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.tick_params(axis="y",length=0,labelsize=10)
        ax.set_title(context["subtitle"],loc="left",fontsize=9,pad=14)
        if context.get("callout"):
            fig.text(.69,.74,context["callout"].format(tried=f"{sum(vals[1:]):g}", trial=f"{vals[1]:g}", repeat=f"{sum(vals[2:]):g}"),ha="left",va="top",fontsize=10,linespacing=1.5,bbox=dict(boxstyle="round,pad=.7",facecolor=theme["callout_color"],edgecolor="none"))
    else:
        x=list(range(len(data))); vals=data.value.to_numpy(); bars=ax.bar(x,vals,width=theme["width"],color=theme["color"])
        ax.bar_label(bars,labels=[f"{v:,.0f}" for v in vals],padding=3,fontsize=12)
        ax.set_xticks(x,data.label); ax.set_ylim(0,max(vals)*1.22); ax.set_yticks([])
        for side in ["top","left","right"]: ax.spines[side].set_visible(False)
        ax.tick_params(axis="x",length=0)
        for i in range(len(data)-1):
            if int(data.iloc[i+1].year)-int(data.iloc[i].year)>1:
                for dx in [-.03,.03]: ax.plot([i+.46+dx,i+.54+dx],[-.025,.025],transform=ax.get_xaxis_transform(),clip_on=False,color="#444",lw=.9)
        y=max(vals)*1.12
        ax.plot([x[0],x[0],x[-1]],[vals[0]*1.14,y,y],color="#555",lw=.8)
        ax.annotate("",xy=(x[-1],vals[-1]*1.10),xytext=(x[-1],y),arrowprops=dict(arrowstyle="->",color="#555",lw=.8))
        growth=(vals[-1]/vals[0]-1)*100
        ax.text((x[0]+x[-1])/2,y+max(vals)*.035,f"{data.iloc[0].label}–{data.iloc[-1].label} net growth {growth:+.0f}%",ha="center",fontsize=12)
    fig.suptitle(context["title"],x=theme["margins"]["left"],ha="left",fontsize=15,fontweight="bold")
    fig.text(theme["margins"]["left"],.025,context["footnote"],fontsize=8,color="#666")
    return fig


def main():
    p=argparse.ArgumentParser(); p.add_argument("--theme",choices=["source","neutral"],default="neutral"); p.add_argument("--output",required=True); p.add_argument("--dpi",type=int,default=200); a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/"config.json").read_text()); data=pd.read_csv(root/"data.csv")
    fig=render(data,cfg["THEME"][a.theme],cfg["CONTEXT"]); fig.savefig(a.output,dpi=a.dpi); plt.close(fig)

if __name__=="__main__": main()
