from common import *
import numpy as np
VT=0.0259; Is=1e-3/np.exp(0.7/VT)
def clean(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
v=np.linspace(0,0.9,500); iexp=Is*(np.exp(v/VT)-1)*1e3
fig,axs=plt.subplots(1,4,figsize=(15,3.9))
titles=["Eksponensial","Ideal","Tegangan konstan","Linier per bagian"]
for k,ax in enumerate(axs):
    ax.set_xlim(-0.3,0.95); ax.set_ylim(-0.6,10); ax.set_yticks([0,2,4,6,8,10]); clean(ax)
    ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=INK,lw=1)
    ax.set_title(titles[k],fontsize=15,weight="bold"); ax.set_xlabel("$v_D$ (V)"); 
    if k==0: ax.set_ylabel("$i_D$ (mA)")
    if k>0: ax.plot(v,iexp,color="#C9D6E3",lw=3,zorder=1)
ax=axs[0]; ax.plot(v,iexp,color=E,lw=3); ax.plot([-0.3,0],[0,0],color=E,lw=3)
ax.text(-0.27,6.0,"$i_D=I_S(e^{v_D/nV_T}-1)$",fontsize=12.5,bbox=dict(fc="white",ec="none",pad=1.5))
ax=axs[1]; ax.plot([-0.3,0],[0,0],color=E,lw=3.5); ax.plot([0,0],[0,10],color=E,lw=3.5)
ax.text(0.08,7.0,"on: $v_D=0$\noff: $i_D=0$",fontsize=12.5,va="top",bbox=dict(fc="white",ec="none",pad=1.5))
ax=axs[2]; ax.plot([-0.3,0.7],[0,0],color=E,lw=3.5); ax.plot([0.7,0.7],[0,10],color=E,lw=3.5)
ax.text(-0.27,7.0,"on: $v_D=V_{D0}$\n$V_{D0}=0{,}7$ V",fontsize=12.5,va="top",bbox=dict(fc="white",ec="none",pad=1.5))
ax=axs[3]; ax.plot([-0.3,0.65],[0,0],color=E,lw=3.5); ax.plot([0.65,0.85],[0,10],color=E,lw=3.5)
ax.text(-0.27,7.0,"on: $v_D=V_{D0}+i_Dr_D$\n$V_{D0}=0{,}65$ V\n$r_D=20\\ \\Omega$",fontsize=12.5,va="top",bbox=dict(fc="white",ec="none",pad=1.5))
fig.subplots_adjust(wspace=0.25); save(fig,"f_models.png")
# load line
fig,ax=plt.subplots(figsize=(7.4,4.8))
VDD,R=5,1e3; vv=np.linspace(0,5,600); ii=Is*(np.exp(np.clip(vv,0,0.8)/VT)-1)*1e3
m=ii<6; ax.plot(vv[m],ii[m],color=E,lw=3,label="kurva dioda (eksponensial)")
ax.plot([0,5],[5,0],color=H,lw=3,label="garis beban: $i_D=(V_{DD}-v_D)/R$")
ax.plot(0.7376,4.2624,"o",ms=11,color=INK,zorder=5)
ax.annotate("titik kerja Q\n(0,738 V; 4,26 mA)",xy=(0.7376,4.2624),xytext=(1.3,3.9),fontsize=13,arrowprops=dict(arrowstyle="->",color=INK))
ax.annotate("$V_{DD}/R$ = 5 mA",xy=(0.02,5),xytext=(0.6,5.7),fontsize=12.5,color=H,arrowprops=dict(arrowstyle="->",color=H)); ax.annotate("$V_{DD}$ = 5 V",xy=(5,0.02),xytext=(4.0,1.9),fontsize=12.5,color=H,arrowprops=dict(arrowstyle="->",color=H))
ax.set_xlim(0,5.2); ax.set_ylim(0,6); ax.set_xlabel("$v_D$ (V)"); ax.set_ylabel("$i_D$ (mA)"); clean(ax)
ax.legend(frameon=False,loc="upper right",fontsize=12,bbox_to_anchor=(1.0,1.02))
save(fig,"f_loadline.png")
# small-signal
fig,ax=plt.subplots(figsize=(7,4.8))
vv=np.linspace(0.55,0.76,400); ii=Is*np.exp(vv/VT)*1e3
ax.plot(vv,ii,color=E,lw=3)
VQ,IQ=0.7,1.0; rd=VT/1e-3
t=np.linspace(0.64,0.76,10); ax.plot(t,IQ+(t-VQ)/rd*1e3*1e-3*1e3/1e3*1e3/1e3,color=H,lw=2.4,ls="--") if False else None
t=np.linspace(0.655,0.745,10); ax.plot(t,IQ+(t-VQ)/rd*1e3,color=H,lw=2.4,ls="--")
ax.plot(VQ,IQ,"o",ms=10,color=INK,zorder=5)
ax.annotate("titik Q: $V_D$ = 0,7 V, $I_D$ = 1 mA",xy=(VQ,IQ),xytext=(0.56,2.0),fontsize=13,arrowprops=dict(arrowstyle="->",color=INK))
ax.text(0.598,3.9,"garis singgung\nkemiringan = $1/r_d$",fontsize=12.5,color=H)
ax.axvspan(VQ-0.005,VQ+0.005,color="#D7EEDF")
ax.text(0.706,0.15,"$v_d$ kecil",fontsize=12,color=G)
ax.set_xlim(0.55,0.76); ax.set_ylim(0,5); ax.set_xlabel("$v_D$ (V)"); ax.set_ylabel("$i_D$ (mA)"); clean(ax)
save(fig,"f_smallsignal.png")
