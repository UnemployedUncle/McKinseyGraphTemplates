from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

def geometry(data, context):
    d=data.copy()
    kind=context["kind"]
    if kind=="dots":
        d["x"]=d.value_pct
        d["y"]=d.attribute.map({a:i for i,a in enumerate(context["attributes"])})
        assert d.x.between(0,100).all() and d.y.notna().all()
        assert not d.duplicated(["attribute","country"]).any()
        # Equal positions would hide a category: offset vertically, not horizontally.
        count=d.groupby(["attribute","value_pct"]).value_pct.transform("size")
        index=d.groupby(["attribute","value_pct"]).cumcount()
        d["y"]=d.y+(index-(count-1)/2)*context.get("overlap_offset",.12)
        return d
    if kind=="allocation":
        assert not d.duplicated(["panel","period","category"]).any()
        assert d.value_pct.between(0,100).all()
        assert np.allclose(d.groupby(["panel","period"]).value_pct.sum(),100)
        assert (d.groupby("period").total_usd_bn.nunique()==1).all()
        d["x"]=d.period.map({p:i for i,p in enumerate(context["periods"])})
        d["order"]=d.apply(lambda r:context["panels"][r.panel].index(r.category),axis=1)
        d=d.sort_values(["panel","x","order"])
        d["height"]=d.value_pct
        d["bottom"]=d.groupby(["panel","period"]).height.cumsum()-d.height
        d["midpoint"]=d.bottom+d.height/2
        d["derived_amount_usd_bn"]=d.total_usd_bn*d.value_pct/100
        return d
    if kind=="ranked_stack":
        assert not d.duplicated(["period","platform"]).any()
        assert d.share_pct.between(0,100).all()
        assert d.groupby("period").share_pct.sum().between(99,101).all()
        d["x"]=d.period.map({p:i for i,p in enumerate(context["periods"])})
        d["tie"]=d.platform.map({p:i for i,p in enumerate(context["platforms"])})
        d["other"]=d.platform.eq(context["other"])
        d=d.sort_values(["x","other","share_pct","tie"],ascending=[True,True,False,True])
        d["height"]=100*d.share_pct/d.groupby("period").share_pct.transform("sum")
        d["bottom"]=d.groupby("period").height.cumsum()-d.height
        d["midpoint"]=d.bottom+d.height/2
        return d
    raise ValueError(kind)

def render(data, theme, context):
    g=geometry(data,context); t=theme; c=context; kind=c["kind"]
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":t["ink"],"axes.labelcolor":t["ink"],"xtick.color":t["ink"],"ytick.color":t["ink"]})
    fig=plt.figure(figsize=c["figsize"],facecolor="white")
    fig.text(.055,.94,c["title"],fontsize=17,fontweight="bold",va="top")
    fig.text(.055,.865,c["subtitle"],fontsize=10,va="top")
    if kind=="dots":
        ax=fig.add_axes([.26,.14,.68,.60]); ax.set_axisbelow(True)
        for country in c["countries"]:
            s=g[g.country==country]
            ax.scatter(s.x,s.y,s=t["dot_size"],color=t["colors"][country],edgecolor="white",linewidth=.65,label=country,zorder=3,alpha=.93)
        for i in range(len(c["attributes"])-1): ax.axhline(i+.5,color=t["grid"],lw=.65,zorder=0)
        ax.set(yticks=range(len(c["attributes"])),yticklabels=c["attributes"],xlim=c["xlim"],xticks=np.arange(0,c["xlim"][1]+1,5)); ax.invert_yaxis()
        ax.set_ylim(len(c["attributes"])-.45,-.55); ax.xaxis.set_major_formatter(PercentFormatter(100,decimals=0)); ax.tick_params(axis="both",length=0)
        ax.legend(loc="lower left",bbox_to_anchor=(0,1.035),ncol=len(c["countries"]),frameon=False,handletextpad=.2,columnspacing=1.0)
        ax.text(c["xlim"][1],2.45,c["annotation"],ha="right",va="top",fontsize=8,color=t["ink"],bbox=dict(facecolor=t["callout"],edgecolor="none",pad=5))
        for s in ax.spines.values():s.set_visible(False)
    elif kind=="allocation":
        for j,(panel,order) in enumerate(c["panels"].items()):
            ax=fig.add_axes([.055+j*.355,.21,.325,.50]); ss=g[g.panel==panel]; ax.set_title(c["panel_titles"][panel],loc="left",fontsize=12,fontweight="bold",pad=12)
            for cat in order:
                s=ss[ss.category==cat]; color=t["colors"][cat]; ax.bar(s.x,s.height,bottom=s.bottom,width=.72,color=color,edgecolor="white",linewidth=.6,label=cat)
                for r in s.itertuples():ax.text(r.x,r.midpoint,f"{r.value_pct:g}%",ha="center",va="center",fontsize=8,color=t["label_colors"][cat],fontweight="bold")
            for r in ss.drop_duplicates("period").itertuples():ax.text(r.x,103,f"${r.total_usd_bn:g}B",ha="center",va="bottom",fontsize=8)
            ax.set(ylim=(0,112),xlim=(-.6,len(c["periods"])-.4),xticks=range(len(c["periods"])),xticklabels=c["period_labels"],yticks=[]);ax.tick_params(axis="x",length=0,labelsize=8)
            ax.legend(loc="upper left",bbox_to_anchor=(0,-.12),ncol=2,frameon=False,fontsize=9)
            for s in ax.spines.values():s.set_visible(False)
        last=g[g.period==c["periods"][-1]]
        callout=c["callout_header"]+"\n\n"+"\n".join(f"{r.value_pct:g}% {r.category}" for r in last.itertuples())+"\n\n"+c["callout_note"]
        fig.text(.775,.68,callout,fontsize=10,va="top",ha="left",linespacing=1.5,bbox=dict(facecolor=t["callout"],edgecolor="none",pad=12))
    elif kind=="ranked_stack":
        ax=fig.add_axes([.06,.17,.53,.62]); table=fig.add_axes([.62,.17,.33,.62],sharey=ax)
        for r in g.itertuples():
            color=t["colors"][r.platform]; ax.bar(r.x,r.height,bottom=r.bottom,width=.64,color=color,edgecolor="white",linewidth=.6)
            ax.text(r.x,r.midpoint,f"{r.share_pct:g}%",ha="center",va="center",fontsize=9,color=t["label_colors"][r.platform],fontweight="bold")
        ax.set(ylim=(0,100),xlim=(-.65,len(c["periods"])-.35),xticks=range(len(c["periods"])),xticklabels=c["period_labels"],yticks=[]); ax.tick_params(axis="x",length=0)
        table.set(xlim=(0,1),ylim=(0,100)); table.axis("off")
        cols=c["growth_columns"]
        for i,col in enumerate(cols):table.text(.51+i*.21,103,c["growth_labels"][i],ha="center",va="bottom",fontsize=8,fontweight="bold")
        latest=g[g.period==c["periods"][-1]]
        for r in latest.itertuples():
            y=r.midpoint; table.scatter(.015,y,marker="s",s=40,color=t["colors"][r.platform]); table.text(.055,y,r.platform,va="center",fontsize=9,fontweight="bold",color=t["ink"])
            for i,col in enumerate(cols):table.text(.51+i*.21,y,f"{getattr(r,col):+g}%",ha="center",va="center",fontsize=9)
            table.axhline(r.bottom,color=t["grid"],lw=.5,zorder=0)
        for s in ax.spines.values():s.set_visible(False)
    fig.text(.055,.035,c["footnote"],fontsize=8,va="bottom",color=t["muted"])
    return fig

def main():
    p=argparse.ArgumentParser(); p.add_argument("--theme",default="source");p.add_argument("--output",required=True);p.add_argument("--dpi",type=int,default=200);a=p.parse_args()
    base=Path(__file__).parent;cfg=json.loads((base/"config.json").read_text()); data=pd.read_csv(base/"data.csv")
    fig=render(data,cfg["THEME"][a.theme],cfg["CONTEXT"]);fig.savefig(a.output,dpi=a.dpi);plt.close(fig)
if __name__=="__main__":main()
