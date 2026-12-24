from common import *
import numpy as np
# ---- profiles rho, E, V (schematic; NA > ND so xn > xp)
xp,xn=1.0,2.5
fig,axs=plt.subplots(3,1,figsize=(7.2,7.6),sharex=True)
x=np.linspace(-3.5,4.5,800)
rho=np.where((x>-xp)&(x<0),-1.0,0)+np.where((x>=0)&(x<xn),xp/xn,0)
Ef=np.where((x>-xp)&(x<0),-(x+xp),0)+np.where((x>=0)&(x<xn),-xp*(xn-x)/xn,0)
V=np.cumsum(-Ef)*(x[1]-x[0]); V-=V[0]
for ax in axs:
    ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=MU,lw=1,ls=":")
    ax.axvspan(-xp,xn,color="#F4F6F9",zorder=0)
    for s in ["top","right","bottom"]: ax.spines[s].set_visible(False)
    ax.set_yticks([])
ax=axs[0]; ax.fill_between(x,rho,color="#CADCF0",step=None); ax.plot(x,rho,color=INK,lw=2)
ax.text(-xp/2,-0.55,"−qN$_A$",ha="center",fontsize=13,weight="bold"); ax.text(xn/2,0.62,"+qN$_D$",ha="center",fontsize=13,weight="bold")
ax.set_ylabel("muatan ρ",fontsize=13); ax.set_ylim(-1.25,1.05)
ax.text(-3.3,0.55,"sisi p",color=H,fontsize=14,weight="bold"); ax.text(3.4,-0.85,"sisi n",color=E,fontsize=14,weight="bold")
ax=axs[1]; ax.fill_between(x,Ef,color="#D7EEDF"); ax.plot(x,Ef,color=G,lw=2.5)
ax.set_ylabel("medan E",fontsize=13); ax.set_ylim(-1.25,0.4)
ax.text(1.3,-0.9,"puncak di sambungan;\narah ke kiri (n → p)",fontsize=12,color=G)
ax=axs[2]; ax.plot(x,V,color=E,lw=2.8)
ax.annotate("",xy=(4.2,V[-1]),xytext=(4.2,0),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.8))
ax.text(4.0,V[-1]/2,"$V_0$",ha="right",va="center",fontsize=16,weight="bold")
ax.set_ylabel("potensial V",fontsize=13); ax.set_ylim(-0.2,V[-1]*1.15)
ax.set_xticks([-xp,0,xn]); ax.set_xticklabels(["$-x_p$","0","$x_n$"],fontsize=14)
axs[2].spines["bottom"].set_visible(True)
fig.subplots_adjust(hspace=0.12)
save(fig,"f_profiles.png")

# ---- band diagrams
def band(ax,Vb,W,title,sub,col):
    x=np.linspace(-5,5,600); step=Vb*(0.5+0.5*np.tanh(x/(W/2.6)))
    Ec=3.6-step; Ev=Ec-2.0
    ax.plot(x,Ec,color=E,lw=2.8); ax.plot(x,Ev,color=INK,lw=2.8)
    ax.axvspan(-W/2,W/2,color="#F4F6F9",zorder=0)
    ax.set_xlim(-5.2,6.6); ax.set_ylim(-2.1,4.6); ax.axis("off")
    ax.plot([2.6,3.2,3.8,4.4],[Ec[-1]+0.22]*4,"o",ms=11,color=E)
    ax.plot([-4.4,-3.8,-3.2,-2.6],[Ev[0]-0.22]*4,"o",ms=11,mfc="white",mec=H,mew=2.2)
    ax.text(5.0,Ec[-1],"$E_C$",va="center",fontsize=13,color=E); ax.text(5.0,Ev[-1],"$E_V$",va="center",fontsize=13)
    ax.annotate("",xy=(-1.0,Ec[0]),xytext=(-1.0,Ec[-1]),arrowprops=dict(arrowstyle="<->",color=col,lw=2))
    ax.plot([-1.3,4.6],[Ec[-1],Ec[-1]],color=col,lw=1,ls=":")
    ax.text(-1.2,(Ec[0]+Ec[-1])/2,sub,ha="right",va="center",fontsize=13,color=col,weight="bold")
    ax.text(0.7,4.35,title,ha="center",fontsize=15,weight="bold")
    ax.text(-3.5,-1.85,"p",fontsize=15,color=H,weight="bold",ha="center"); ax.text(3.5,-1.85,"n",fontsize=15,color=E,weight="bold",ha="center")
    ax.text(0,-1.85,"W",fontsize=13,ha="center")
fig,axs=plt.subplots(1,3,figsize=(15,4.3))
band(axs[0],1.6,2.0,"Tanpa bias","$qV_0$",INK)
band(axs[1],0.7,1.3,"Prategangan maju $V_F$","$q(V_0-V_F)$",G)
band(axs[2],2.6,3.0,"Prategangan mundur $V_R$","$q(V_0+V_R)$",H)
fig.subplots_adjust(wspace=0.02)
save(fig,"f_band3.png")
for i,(Vb,W,t,s,c,n) in enumerate([(1.6,2.0,"Tanpa bias","$qV_0$",INK,"f_band_eq.png"),(0.7,1.3,"Maju: bukit lebih rendah","$q(V_0-V_F)$",G,"f_band_fwd.png"),(2.6,3.0,"Mundur: bukit lebih tinggi","$q(V_0+V_R)$",H,"f_band_rev.png")]):
    fig,ax=plt.subplots(figsize=(6,4.3)); band(ax,Vb,W,t,s,c); save(fig,n)
