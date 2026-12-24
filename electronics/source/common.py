import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle
INK="#1B2A41"; E="#1F6FB2"; H="#D9480F"; G="#2E8B57"; MU="#6B7B8C"
PFILL="#FBE3D6"; NFILL="#DCE8F5"; DFILL="#FFFFFF"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"axes.edgecolor":INK,"axes.labelcolor":INK,
  "xtick.color":INK,"ytick.color":INK,"text.color":INK,"mathtext.fontset":"dejavusans"})
from matplotlib.ticker import ScalarFormatter, FuncFormatter
def koma(fig):
    for ax in fig.axes:
        for a in (ax.xaxis,ax.yaxis):
            if type(a.get_major_formatter()) is ScalarFormatter and ax.axison: a.set_major_formatter(FuncFormatter(lambda v,p: f"{round(v,6):g}".replace(".",",").replace("-","−")))
def save(fig,name): koma(fig); fig.savefig("img/"+name,dpi=200,bbox_inches="tight",facecolor="white"); plt.close(fig)
def arrow(ax,x0,y0,x1,y1,c=INK,lw=2.4,ms=18,style="-|>",ls="-"):
    ax.add_patch(FancyArrowPatch((x0,y0),(x1,y1),arrowstyle=style,mutation_scale=ms,color=c,lw=lw,linestyle=ls))
def hole(ax,x,y,r=0.17): ax.add_patch(Circle((x,y),r,fc="white",ec=H,lw=2.4,zorder=4))
def elec(ax,x,y,r=0.17): ax.add_patch(Circle((x,y),r,fc=E,ec=E,lw=2,zorder=4))
def ion(ax,x,y,s,c,a=0.34):
    ax.add_patch(Rectangle((x-a/2,y-a/2),a,a,fc="white",ec=c,lw=1.8,zorder=3))
    ax.text(x,y-0.01,s,ha="center",va="center",fontsize=12,weight="bold",color=c,zorder=5)
