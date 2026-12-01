import argparse
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def render(data, theme, context):
    d=data.sort_values("order", kind="stable")
    if d["order"].duplicated().any():
        raise ValueError("Duplicate order")
    fig=plt.figure(figsize=theme["figsize"],facecolor=theme["background"])
    fig.text(.02,.96,context["title"],va="top",fontsize=theme["title_size"],color=theme["text"],wrap=True)
    ax=fig.add_axes(theme["axes"])
    ax.set_facecolor(theme["background"])
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,labelcolor=theme["text"])
    if context["kind"]=="horizontal":
        v=d.value.to_numpy(float)
        if not np.isfinite(v).all() or (v<0).any() or (v>100).any(): raise ValueError("Invalid percent")
        y=np.arange(len(d))
        ax.barh(y,v,color=[theme["colors"][int(i)] for i in d.highlight],height=theme["bar_width"])
        ax.set_yticks(y,d.category,fontsize=theme["label_size"])
        ax.invert_yaxis(); ax.set_xlim(0,max(v)*1.12+1); ax.set_xticks([])
        ax.axvline(0,color=theme["line"],lw=.7)
        for i,z in enumerate(v): ax.text(z+max(v)*.008,i,f"{z:g}%",va="center",fontsize=theme["label_size"],color=theme["text"])
    else:
        v=d[["creative","media"]].to_numpy(float)
        if not np.isfinite(v).all() or (v<0).any() or (v>100).any(): raise ValueError("Invalid percent")
        x=np.arange(len(d)); w=theme["bar_width"]
        for j,name in enumerate(context["series_labels"]):
            pos=x+(j-.5)*w
            ax.bar(pos,v[:,j],width=w,color=theme["colors"][j],label=name)
            for p,z in zip(pos,v[:,j]): ax.text(p,z*.5,f"{z:g}",ha="center",va="center",fontsize=theme["label_size"],color=theme["bar_text"][j])
        ax.set_xticks(x,d.category,fontsize=theme["label_size"]); ax.set_yticks([])
        ax.set_ylim(0,max(v.flat)*1.15+1); ax.set_xlim(-.55,len(d)-.45)
        ax.set_title(context["panel_title"],loc="left",fontsize=theme["label_size"],color=theme["text"])
        ax.legend(loc="upper center",bbox_to_anchor=(.5,-.17),ncol=2,frameon=False,fontsize=theme["label_size"])
        for i,k in enumerate(context["kpis"]):
            yy=.72-i*.35
            fig.text(.02,yy,f"{k['value']}%",fontsize=theme["title_size"]+5,fontweight="bold",color=theme.get("kpi_color",theme["colors"][0]))
            fig.text(.02,yy-.05,k["label"],fontsize=theme["label_size"],va="top",color=theme["text"])
            fig.text(.02,yy-.18,f"{'↓' if k['change_pp']<0 else '↑'} {k['change_pp']:+g} pp YoY",fontsize=theme["label_size"],color=theme.get("kpi_color",theme["colors"][0]))
    if context.get("footnote"): fig.text(.02,.025,context["footnote"],fontsize=theme["foot_size"],color=theme["text"])
    return fig

def main():
    p=argparse.ArgumentParser(); base=Path(__file__).parent
    p.add_argument("--data",type=Path,default=base/"data.csv"); p.add_argument("--config",type=Path,default=base/"config.json")
    p.add_argument("--theme",choices=["source","neutral"],default="source"); p.add_argument("--output",type=Path,required=True); p.add_argument("--dpi",type=int,default=200)
    a=p.parse_args(); c=json.loads(a.config.read_text()); f=render(pd.read_csv(a.data),c["THEME"][a.theme],c["CONTEXT"]); a.output.parent.mkdir(parents=True,exist_ok=True); f.savefig(a.output,dpi=a.dpi); plt.close(f)
if __name__=="__main__": main()
