from pathlib import Path
import argparse,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

def geometry(data,context):
    d=data.copy()
    if context["kind"]=="dumbbell":
        assert not d.label.duplicated().any()
        assert d[["mid_pct","best_pct"]].apply(lambda s:s.between(0,100).all()).all()
        d["y"]=np.arange(len(d))
        d["gap_pp"]=d.best_pct-d.mid_pct
    else:
        assert not d.duplicated(["year","quarter"]).any()
        assert d.quarter.between(1,4).all()
        assert d.groupby("year").annual_pct.nunique().eq(1).all()
        d=d.sort_values(["year","quarter"]).reset_index(drop=True)
        groups={y:i for i,y in enumerate(d.year.unique())}
        d["x"]=d.year.map(groups)*5+d.quarter-1
        d["bottom"]=np.minimum(0,d.yoy_pct)
        d["height"]=abs(d.yoy_pct)
    return d

def render(data,theme,context):
    d=geometry(data,context); t=theme; c=context
    fig=plt.figure(figsize=c["figsize"],facecolor=t["bg"])
    fig.text(.04,.93,c["title"],fontsize=19,weight="bold",color=t["ink"],va="top")
    fig.text(.04,.84,c["subtitle"],fontsize=11,color=t["ink"],va="top")
    if c["kind"]=="dumbbell":
        ax=fig.add_axes([.39,.21,.49,.55],facecolor=t["bg"])
        ax.set_xlim(*c["xlim"]); ax.set_ylim(len(d)-.5,-.5); ax.set_yticks([])
        ax.set_xticks(np.arange(c["xlim"][0],101,10)); ax.grid(axis="x",color=t["grid"]); ax.set_axisbelow(True)
        cm=LinearSegmentedColormap.from_list("gap",t["colors"])
        for r in d.itertuples():
            xs=np.linspace(r.mid_pct,r.best_pct,41)
            seg=[[(a,r.y),(b,r.y)] for a,b in zip(xs[:-1],xs[1:])]
            lc=LineCollection(seg,cmap=cm,linewidths=4); lc.set_array(np.linspace(0,1,len(seg))); ax.add_collection(lc)
            ax.scatter([r.mid_pct,r.best_pct],[r.y,r.y],s=130,c=t["colors"],zorder=3)
            direction=1 if r.best_pct>=r.mid_pct else -1
            for x,sign in [(r.mid_pct,-direction),(r.best_pct,direction)]:
                ax.annotate(f"{x:g}",(x,r.y),xytext=(sign*10,0),textcoords="offset points",ha="left" if sign>0 else "right",va="center",weight="bold",color=t["ink"])
            ax.text(-.72,r.y,r.label+"\n"+r.description,transform=ax.get_yaxis_transform(),va="center",fontsize=10,color=t["ink"],clip_on=False)
            ax.text(1.13,r.y,f"{r.gap_pp:+g} pts",transform=ax.get_yaxis_transform(),ha="center",va="center",weight="bold",color=t["ink"],bbox=dict(facecolor=t["box"],edgecolor="none",boxstyle="round,pad=.4"),clip_on=False)
        ax.text(1.13,1.07,"Gap",transform=ax.transAxes,ha="center",weight="bold",color=t["ink"])
        ax.legend([Line2D([],[],marker="o",linestyle="",color=x,markersize=9) for x in t["colors"]],c["series"],loc="upper center",bbox_to_anchor=(.5,-.12),ncol=2,frameon=False)
        ax.set_xlabel("% of organizations in each group")
    else:
        ax=fig.add_axes([.08,.23,.86,.55],facecolor=t["bg"])
        ax.axhline(0,color=t["ink"],lw=1)
        for i,(year,g) in enumerate(d.groupby("year",sort=True)):
            for r in g.itertuples():
                ax.bar(r.x,r.yoy_pct,width=.94,color=t["colors"][r.quarter-1])
                ax.text(r.x,r.yoy_pct+(.09 if r.yoy_pct>=0 else -.09),f"{r.yoy_pct:.1f}",ha="center",va="bottom" if r.yoy_pct>=0 else "top",fontsize=9,color=t["ink"],bbox=dict(facecolor=t["bg"],edgecolor="none",pad=.25),zorder=4)
            lo=g.x.min()-.48; hi=g.x.max()+.48; a=g.annual_pct.iloc[0]
            ax.hlines(a,lo,hi,color=t["ink"],linestyles="dashed",lw=1)
            ax.annotate(f"{a:g}%",(hi,a),xytext=(3,0),textcoords="offset points",ha="left",va="center",weight="bold",color=t["ink"],fontsize=9,bbox=dict(facecolor=t["bg"],edgecolor="none",pad=.5))
            ax.text((lo+hi)/2,.99,str(year)+(" YTD" if len(g)<4 else ""),transform=ax.get_xaxis_transform(),ha="center",va="bottom",weight="bold")
            if i: ax.axvline(lo-.5,color=t["grid"],lw=1)
        ax.set_xticks([]); ax.set_ylim(*c["ylim"]); ax.set_yticks([]); ax.margins(x=.04)
        handles=[plt.Rectangle((0,0),1,1,color=x) for x in t["colors"]]+[Line2D([],[],color=t["ink"],linestyle="--")]
        ax.legend(handles,["Q1","Q2","Q3","Q4","Annual / YTD growth"],loc="upper left",bbox_to_anchor=(0,-.06),ncol=5,frameon=False,fontsize=9)
    for sp in ax.spines.values():sp.set_visible(False)
    fig.text(.04,.055,c["footnote"],fontsize=9,color=t["ink"],va="bottom",wrap=True)
    return fig

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--theme",choices=["source","neutral"],default="neutral");p.add_argument("--output",required=True);p.add_argument("--geometry");p.add_argument("--dpi",type=int,default=200);a=p.parse_args()
    root=Path(__file__).parent; cfg=json.loads((root/"config.json").read_text());d=pd.read_csv(root/"data.csv");c=cfg["CONTEXT"]
    if a.geometry:geometry(d,c).to_csv(a.geometry,index=False)
    f=render(d,cfg["THEME"][a.theme],c);f.savefig(a.output,dpi=a.dpi);plt.close(f)
