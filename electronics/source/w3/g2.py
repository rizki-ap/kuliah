from common import *
import numpy as np
def clean(ax,xl=True):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    ax.axhline(0,color=INK,lw=1)
T=1.0; t=np.linspace(0,2*T,2000); Vp=10; VD=0.7
vs=Vp*np.sin(2*np.pi*t/T)
# ---- half wave
fig,ax=plt.subplots(figsize=(8,3.9))
vo=np.where(vs>VD,vs-VD,0)
ax.plot(t,vs,color=MU,lw=2,ls="--",label="$v_S$"); ax.plot(t,vo,color=E,lw=3.2,label="$v_O$")
on=vs>VD
for k in range(2): ax.axvspan(k*T+np.arcsin(VD/Vp)/(2*np.pi), k*T+0.5-np.arcsin(VD/Vp)/(2*np.pi), color="#D7EEDF",alpha=0.6,lw=0)
ax.text(0.25,Vp+0.9,"D on",ha="center",color=G,fontsize=13,weight="bold"); ax.text(0.75,Vp*0.2+0.9,"D off: $v_O$ = 0",ha="center",color=H,fontsize=13,weight="bold")
ax.annotate("",xy=(0.25,Vp-VD),xytext=(0.25,0),arrowprops=dict(arrowstyle="<->",color=E,lw=1.6)); ax.text(0.27,(Vp-VD)/2,"$V_s - V_{D0}$",color=E,fontsize=13,bbox=dict(fc="white",ec="none",pad=1))
ax.annotate("PIV = $V_s$: dioda menahan\nseluruh puncak negatif",xy=(0.75,-Vp),xytext=(0.95,-6.0),fontsize=12,color=H,arrowprops=dict(arrowstyle="->",color=H),bbox=dict(fc="white",ec="none",pad=1))
ax.set_ylim(-11.5,12.5); ax.set_xlim(0,2); ax.set_xticks([0,0.5,1,1.5,2]); ax.set_xticklabels(["0","T/2","T","3T/2","2T"]); ax.set_yticks([]); clean(ax)
ax.legend(frameon=False,loc="lower left",ncol=2,fontsize=13)
save(fig,"f_hw.png")
# ---- full wave
fig,ax=plt.subplots(figsize=(8,3.9))
vo2=np.maximum(np.abs(vs)-2*VD,0)
ax.plot(t,vs,color=MU,lw=2,ls="--",label="$v_S$"); ax.plot(t,vo2,color=E,lw=3.2,label="$v_O$")
ax.annotate("",xy=(0.75,Vp-2*VD),xytext=(0.75,0),arrowprops=dict(arrowstyle="<->",color=E,lw=1.6)); ax.text(0.77,(Vp-2*VD)/2,"$V_p$",color=E,fontsize=13,bbox=dict(fc="white",ec="none",pad=1))
ax.annotate("",xy=(0.25,-12.0),xytext=(0.75,-12.0),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.4)); ax.text(0.8,-12.0,"periode keluaran = T/2  →  frekuensi 2f = 100 Hz",ha="left",va="center",fontsize=12)
ax.set_ylim(-13,12.5); ax.set_xlim(0,2); ax.set_xticks([0,0.5,1,1.5,2]); ax.set_xticklabels(["0","T/2","T","3T/2","2T"]); ax.set_yticks([]); clean(ax)
ax.legend(frameon=False,loc="upper right",ncol=2,fontsize=13,bbox_to_anchor=(1,1.12))
save(fig,"f_fw.png")
# ---- ripple with C (full wave, exaggerated)
dt=t[1]-t[0]; RC=3.2*T; Vo=np.zeros_like(t); iD=np.zeros_like(t); v=0
src=np.abs(vs)-2*VD
for k in range(len(t)):
    vd=v*np.exp(-dt/RC)
    if src[k]>vd: 
        iD[k]=(src[k]-v)/dt*1.0+src[k]/RC if k>0 else 0; v=src[k]
    else: v=vd
    Vo[k]=v
iD=np.clip(iD,0,None); iD[:5]=0; ss=iD[t>0.9].max(); iD=np.clip(iD/ss,0,1.15)
fig,(a1,a2)=plt.subplots(2,1,figsize=(8,5.6),sharex=True,gridspec_kw={"height_ratios":[2.2,1]})
a1.plot(t,src,color=MU,lw=1.8,ls="--",label="tanpa C"); a1.plot(t,Vo,color=E,lw=3.2,label="dengan C")
m=(t>0.9)&(t<1.6); Vmax=Vo[m].max(); Vmin=Vo[(t>1.1)&(t<1.3)].min()
a1.axhline(Vmax,color=INK,lw=0.8,ls=":"); a1.axhline(Vmin,color=INK,lw=0.8,ls=":")
a1.annotate("",xy=(1.92,Vmax),xytext=(1.92,Vmin),arrowprops=dict(arrowstyle="<->",color=H,lw=1.8)); a1.text(1.9,(Vmax+Vmin)/2,"$V_r$ ",ha="right",va="center",color=H,fontsize=15,weight="bold")
a1.text(0.52,Vmax+0.35,"$V_p = V_s - 2V_{D0}$",fontsize=13)
a1.annotate("C membuang muatan ke R\n(dioda off)",xy=(1.12,Vo[np.argmin(abs(t-1.12))]),xytext=(0.62,3.0),fontsize=12,arrowprops=dict(arrowstyle="->",color=INK),bbox=dict(fc="white",ec="none",pad=1.5))
a1.set_ylim(0,10.5); a1.set_yticks([]); clean(a1); a1.legend(frameon=True,facecolor="white",edgecolor="white",framealpha=1,loc="lower right",fontsize=12,ncol=2)
a2.plot(t,iD,color=G,lw=2.6); a2.set_ylim(0,1.25); a2.set_ylabel("$i_D$",fontsize=14); a2.set_yticks([]); clean(a2)
a2.text(0.84,0.5,"on sebentar (Δt),\narus besar",fontsize=12,color=G)
a2.set_xticks([0.5,1,1.5,2]); a2.set_xticklabels(["T/2","T","3T/2","2T"]); a2.set_xlim(0.5,2)
fig.subplots_adjust(hspace=0.12); save(fig,"f_ripple.png")
# ---- simulation result
d=np.loadtxt("sim05.txt"); tt=(d[:,0]-0.3)*1e3; m=tt<=40
fig,(a1,a2)=plt.subplots(2,1,figsize=(8,5.0),sharex=True,gridspec_kw={"height_ratios":[1.6,1]})
a1.plot(tt[m],d[m,1],color=MU,lw=1.5,ls="--",label="$|v_S|$"); a1.plot(tt[m],d[m,2],color=E,lw=2.8,label="$v_O$")
a1.set_ylim(12.5,18.6); a1.set_ylabel("V"); clean(a1); a1.legend(frameon=False,loc="upper right",ncol=2)
a1.text(0,18.1,"puncak 13,9 V · ripple 0,49 V",fontsize=12.5,color=E,weight="bold")
a2.plot(tt[m],d[m,3],color=G,lw=2.4); a2.set_ylabel("$i_D$ (A)"); clean(a2); a2.set_xlabel("waktu (ms)")
a2.set_ylim(0,3.3); a2.text(7,2.9,"puncak arus dioda 2,5 A",fontsize=12.5,color=G,weight="bold")
fig.subplots_adjust(hspace=0.1); save(fig,"f_sim.png")
