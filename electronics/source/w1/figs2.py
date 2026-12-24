import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, FancyBboxPatch, Polygon
INK="#1B2A41"; E="#1F6FB2"; H="#D9480F"; BAND="#C9D6E3"; CB="#DCE8F5"; MUTED="#6B7B8C"; GRN="#2E7D32"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"text.color":INK})
def arrow(ax,x0,y0,x1,y1,c=INK,lw=2,ms=16,style="-|>",ls="-"):
    ax.add_patch(FancyArrowPatch((x0,y0),(x1,y1),arrowstyle=style,mutation_scale=ms,color=c,lw=lw,linestyle=ls))
def save(fig,n): fig.savefig("img/"+n,dpi=200,bbox_inches="tight",facecolor="white"); plt.close(fig)

# ---------- concept chain ----------
fig,ax=plt.subplots(figsize=(15,4.2)); ax.set_xlim(0,30); ax.set_ylim(0,8.4); ax.set_aspect("equal"); ax.axis("off")
titles=["1. Orbit","2. Level energi","3. Pita energi","4. Pembawa bebas","5. Konduktivitas"]
caps=["tiap orbit = satu energi\nyang diizinkan",
      "valensi = level terisi teratas\nkosong = level berikutnya",
      "di kristal, level dari ~10²² atom\nmelebar menjadi pita",
      "elektron di pita konduksi\n+ hole di pita valensi",
      "makin banyak pembawa,\nmakin besar σ"]
xs=[3,9,15,21,27]
for x,t,c in zip(xs,titles,caps):
    ax.add_patch(FancyBboxPatch((x-2.6,1.3),5.2,5.6,boxstyle="round,pad=0.1,rounding_size=0.4",fc="#F4F7FB",ec="#C9D6E3",lw=1.5))
    ax.text(x,7.25,t,ha="center",fontsize=14,weight="bold")
    ax.text(x,0.55,c,ha="center",va="center",fontsize=10.5,color=INK)
for a,b in zip(xs[:-1],xs[1:]): arrow(ax,a+2.75,4.1,b-2.75,4.1,lw=2.5,ms=18)
# 1 orbit
x=3; ax.add_patch(Circle((x,4.1),0.35,color=E))
for r,n in [(0.9,2),(1.5,8),(2.1,4)]:
    ax.add_patch(Circle((x,4.1),r,fill=False,ec=MUTED,lw=1))
    for k in range(n):
        a=2*np.pi*k/n+0.3; ax.add_patch(Circle((x+r*np.cos(a),4.1+r*np.sin(a)),0.12,color=INK if r<2 else H))
ax.text(x+1.5,6.2,"4 elektron\nvalensi",fontsize=9,color=H,ha="center")
# 2 levels
x=9; ax.plot([x-1.6,x+1.6],[5.6,5.6],color=E,lw=3); ax.text(x,5.85,"level kosong",ha="center",fontsize=9.5,color=E)
ax.plot([x-1.6,x+1.6],[3.2,3.2],color=INK,lw=3); ax.text(x,2.6,"level valensi",ha="center",fontsize=9.5)
for xx in np.linspace(x-1.2,x+1.2,4): ax.add_patch(Circle((xx,3.45),0.14,color=H))
arrow(ax,x+1.9,3.3,x+1.9,5.5,style="<|-|>",ms=12); ax.text(x+2.0,4.35,"ΔE",fontsize=10)
# 3 bands
x=15; ax.add_patch(Rectangle((x-1.7,4.9),3.4,1.4,fc=CB,ec=E,lw=2)); ax.text(x,5.6,"pita konduksi",ha="center",fontsize=9.5)
ax.add_patch(Rectangle((x-1.7,1.9),3.4,1.6,fc=BAND,ec=INK,lw=2)); ax.text(x,2.7,"pita valensi",ha="center",fontsize=9.5)
arrow(ax,x+2.0,3.5,x+2.0,4.9,style="<|-|>",ms=12); ax.text(x+2.1,4.1,"$E_g$",fontsize=11)
# 4 carriers
x=21; ax.add_patch(Rectangle((x-1.7,4.9),3.4,1.4,fc=CB,ec=E,lw=2)); ax.add_patch(Rectangle((x-1.7,1.9),3.4,1.6,fc=BAND,ec=INK,lw=2))
ax.add_patch(Circle((x-0.6,5.25),0.18,color=E)); ax.add_patch(Circle((x+0.7,5.25),0.18,color=E))
ax.add_patch(Circle((x-0.6,3.15),0.18,fc="white",ec=H,lw=2)); ax.add_patch(Circle((x+0.7,3.15),0.18,fc="white",ec=H,lw=2))
arrow(ax,x-0.6,3.4,x-0.6,4.95,c=E,lw=2,ms=12)
ax.text(x,4.15,"panas/cahaya",fontsize=8.5,color=MUTED,ha="left")
# 5 sigma
x=27; ax.text(x,4.6,r"$\sigma=q\,(n\mu_n+p\mu_p)$",ha="center",fontsize=14)
ax.text(x,3.4,"n = elektron di pita konduksi\np = hole di pita valensi",ha="center",fontsize=9.5,color=MUTED)
save(fig,"f_chain.png")

# ---------- parking garage analogy ----------
def car(ax,x,y,c=E,w=1.1,h=0.55):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0.02,rounding_size=0.15",fc=c,ec=INK,lw=1))
    ax.add_patch(Circle((x-w*0.28,y-h/2),0.11,color=INK)); ax.add_patch(Circle((x+w*0.28,y-h/2),0.11,color=INK))
def empty(ax,x,y,w=1.1,h=0.55):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0.02,rounding_size=0.15",fc="white",ec=H,lw=2,ls="--"))
def garage(ax,title,upper,lower,ramp=True,note=None,single=False):
    ax.set_xlim(0,10); ax.set_ylim(0,8.2); ax.set_aspect("equal"); ax.axis("off")
    ax.text(5,7.8,title,ha="center",fontsize=13,weight="bold")
    if single:
        ax.add_patch(Rectangle((0.6,2.2),8.8,1.6,fc=BAND,ec=INK,lw=2)); ax.text(9.3,4.0,"satu lantai, setengah penuh",ha="right",fontsize=10)
        for i,x in enumerate(np.linspace(1.3,8.7,7)):
            (car if i in lower else empty)(ax,x,2.9)
        arrow(ax,4.5,3.55,3.0,3.55,c=E,lw=1.8,ms=11)
    else:
        ax.add_patch(Rectangle((0.6,4.9),8.8,1.6,fc=CB,ec=E,lw=2)); ax.text(9.3,6.7,"lantai atas = pita konduksi",ha="right",fontsize=10,color=E)
        ax.add_patch(Rectangle((0.6,1.6),8.8,1.6,fc=BAND,ec=INK,lw=2)); ax.text(9.3,3.45,"lantai bawah = pita valensi",ha="right",fontsize=10)
        for i,x in enumerate(np.linspace(1.3,8.7,7)):
            if i in upper: car(ax,x,5.6)
            (car if i in lower else empty)(ax,x,2.3)
        ax.plot([0.6,0.25,0.25,0.6],[3.2,3.2,4.9,4.9],color=MUTED,lw=1.5); ax.text(0.1,4.05,"$E_g$",fontsize=12,ha="right")
    if note: ax.text(5,0.15,note,ha="center",fontsize=10.5,color=INK)
fig,axs=plt.subplots(1,3,figsize=(16,5.2))
garage(axs[0],"A. Lantai bawah penuh",upper=[],lower=list(range(7)),
       note="Tidak ada tempat kosong → tidak ada\nmobil yang bisa bergerak → tidak ada arus")
garage(axs[1],"B. Satu mobil naik ke atas",upper=[2],lower=[0,1,3,4,5,6],
       note="Mobil di atas bebas melaju (elektron bebas);\ntempat kosong di bawah ikut berpindah (hole)")
ax=axs[1]; arrow(ax,3.77,3.0,3.77,4.95,c=GRN,lw=2.5,ms=14); ax.text(4.0,4.35,"butuh energi ≥ $E_g$",fontsize=9.5,color=GRN)
arrow(ax,4.4,6.3,7.0,6.3,c=E,lw=2,ms=12)
arrow(ax,5.0,2.95,4.2,2.95,c=E,lw=1.8,ms=10)
arrow(ax,3.3,1.35,5.6,1.35,c=H,lw=1.8,ms=10,ls="--"); ax.text(5.8,1.25,"hole",fontsize=9.5,color=H)
garage(axs[2],"C. Konduktor",upper=[],lower=[0,1,3,5],single=True,
       note="Selalu ada tempat kosong di sebelahnya →\nmobil langsung bisa bergerak (σ besar)")
save(fig,"f_parking.png")
print("ok")
