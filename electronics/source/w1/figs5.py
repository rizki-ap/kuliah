import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
INK="#1B2A41"; E="#1F6FB2"; H="#D9531E"; G="#2E8B57"; CB="#DCE8F5"; VB="#C9D6E3"; MU="#6B7B8C"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
fig,axs=plt.subplots(1,3,figsize=(15.5,4.9))
EC,EV=6.2,1.8; X0,X1=1.2,7.4; D=0.8
def frame(ax,title):
    ax.set_xlim(0,10.2); ax.set_ylim(-0.2,8.9); ax.axis("off")
    ax.add_patch(Rectangle((X0,EC),X1-X0,1.6,fc=CB,ec=E,lw=2)); ax.add_patch(Rectangle((X0,0.2),X1-X0,EV-0.2,fc=VB,ec=INK,lw=2))
    ax.text(X1-0.12,EC+1.32,"pita konduksi",ha="right",va="center",fontsize=11.5,color=E)
    ax.text(X1-0.12,0.5,"pita valensi",ha="right",va="center",fontsize=11.5)
    ax.text(X0-0.12,EC,"$E_C$",va="center",ha="right",fontsize=13); ax.text(X0-0.12,EV,"$E_V$",va="center",ha="right",fontsize=13)
    ax.text(5,8.6,title,ha="center",fontsize=15,weight="bold")
def arrow(ax,x,y0,y1,c=G): ax.add_patch(FancyArrowPatch((x,y0),(x,y1),arrowstyle="-|>",mutation_scale=18,color=c,lw=2.4))
def dot(ax,x,y,filled=True,c=E): ax.plot(x,y,"o",ms=12,mfc=c if filled else "white",mec=c,mew=2.2,zorder=5)
def bracket(ax,y0,y1,txt):
    x=X1+0.25; ax.plot([x,x+0.15,x+0.15,x],[y0,y0,y1,y1],color=G,lw=2)
    ax.text(x+0.35,(y0+y1)/2,txt,va="center",fontsize=12.5,color=G,weight="bold")
def gap(ax,y,t): ax.text((X0+X1)/2+0.9,y,t,ha="center",va="center",fontsize=11.5,color=MU,style="italic")
xs=[2.0,3.25,4.5,5.75]
# A
ax=axs[0]; frame(ax,"Si murni")
arrow(ax,2.2,EV+0.05,EC+0.55); dot(ax,2.2,EC+0.6); dot(ax,2.2,EV-0.55,False,H)
gap(ax,(EC+EV)/2+0.7,"celah kosong")
bracket(ax,EV,EC,"1,12 eV\n≈ 43 kT")
ax.text(5,-0.15,"sedikit sekali elektron yang naik",ha="center",va="top",fontsize=12.5)
# B
ax=axs[1]; frame(ax,"Tipe-n: level donor $E_D$")
ED=EC-D
for x in xs+[7.0]: ax.plot([x-0.38,x+0.38],[ED,ED],color=INK,lw=3)
for x in xs:
    arrow(ax,x,ED+0.1,EC+0.5); dot(ax,x,EC+0.55)
    ax.text(x,ED-0.32,"+",ha="center",va="center",fontsize=14,weight="bold",color=H)
dot(ax,7.0,ED)
ax.text((X0+X1)/2,ED-0.85,"level donor $E_D$ (atom P, As)",ha="center",fontsize=11.5)
gap(ax,(ED+EV)/2-0.5,"celah tetap 1,12 eV")
bracket(ax,ED,EC,"≈0,045 eV\n≈ 1,7 kT")
ax.text(5,-0.15,"hampir semua donor melepas elektronnya\n(+ = ion donor yang tertinggal)",ha="center",va="top",fontsize=12.5)
# C
ax=axs[2]; frame(ax,"Tipe-p: level akseptor $E_A$")
EA=EV+D
for x in xs+[7.0]: ax.plot([x-0.38,x+0.38],[EA,EA],color=INK,lw=3)
for x in xs:
    arrow(ax,x,EV-0.3,EA-0.15); dot(ax,x,EA+0.02); dot(ax,x,EV-0.55,False,H)
    ax.text(x,EA+0.4,"−",ha="center",va="center",fontsize=15,weight="bold",color=E)
ax.text((X0+X1)/2,EA+0.95,"level akseptor $E_A$ (atom B, Ga)",ha="center",fontsize=11.5)
gap(ax,(EA+EC)/2+0.55,"celah tetap 1,12 eV")
bracket(ax,EV,EA,"≈0,045 eV\n≈ 1,7 kT")
ax.text(5,-0.15,"hampir semua akseptor menangkap elektron\n→ hole tertinggal di pita valensi",ha="center",va="top",fontsize=12.5)
fig.subplots_adjust(wspace=0.04)
fig.savefig("img/f_dopant_levels.png",dpi=200,bbox_inches="tight",facecolor="white")
