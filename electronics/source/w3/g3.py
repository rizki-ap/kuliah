from common import *
import numpy as np
Vp=10
def clean(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
def transfer(vi,lo=None,hi=None):
    vo=vi.copy()
    if hi is not None: vo=np.minimum(vo,hi)
    if lo is not None: vo=np.maximum(vo,lo)
    return vo
# ---- construction figure: clipper (b), VB=3, VD0=0.7
hi=3.7
fig=plt.figure(figsize=(10,7.6))
gs=fig.add_gridspec(2,2,width_ratios=[1,1.35],height_ratios=[1,0.9],wspace=0.08,hspace=0.08)
at=fig.add_subplot(gs[0,0]); aw=fig.add_subplot(gs[0,1]); ai=fig.add_subplot(gs[1,0])
vi=np.linspace(-11,11,300)
at.plot(vi,transfer(vi,hi=hi),color=E,lw=3.2); at.plot(vi,vi,color=MU,lw=1,ls=":")
at.axhline(0,color=INK,lw=1); at.axvline(0,color=INK,lw=1)
at.set_xlim(-11,11); at.set_ylim(-11,11); at.set_xticks([]); at.set_yticks([-10,0,3.7,10]); at.set_yticklabels(["−10","0","3,7","10"])
at.set_ylabel("$v_O$ (V)",fontsize=14); at.set_title("Karakteristik transfer",fontsize=14,weight="bold")
at.text(-1.0,7.0,"D on:\n$v_O$ = $V_B$ + 0,7",fontsize=12.5,color=G,ha="right"); at.text(-10.5,-4,"D off:\n$v_O$ = $v_I$",fontsize=12.5,color=E)
clean(at)
tt=np.linspace(0,2,500); vin=Vp*np.sin(2*np.pi*tt)
ai.plot(vin,tt,color=INK,lw=2.5); ai.set_ylim(2,0); ai.set_xlim(-11,11); ai.axvline(0,color=INK,lw=1)
ai.set_xticks([-10,0,10]); ai.set_xlabel("$v_I$ (V)",fontsize=14); ai.set_yticks([]); ai.set_ylabel("waktu ↓",fontsize=13)
ai.set_title("masukan $v_I$ = 10 sin ωt",fontsize=13,y=-0.42)
clean(ai)
aw.plot(tt,vin,color=MU,lw=1.6,ls="--",label="$v_I$"); aw.plot(tt,transfer(vin,hi=hi),color=E,lw=3.2,label="$v_O$")
aw.axhline(hi,color=G,lw=1,ls=":"); aw.axhline(0,color=INK,lw=1)
aw.set_ylim(-11,11); aw.set_xlim(0,2); aw.set_yticks([]); aw.set_xticks([]); aw.set_title("keluaran $v_O$",fontsize=14,weight="bold")
aw.legend(frameon=False,loc="upper right",ncol=2,fontsize=12); clean(aw)
aw.text(0.53,hi+1.2,"terpotong\ndi 3,7 V",color=G,fontsize=12.5,weight="bold")
fig.text(0.62,0.28,"Cara pakai: ambil nilai $v_I$ pada\nsetiap saat (panel bawah), naikkan\nke kurva transfer, lalu bawa\nnilai $v_O$ ke panel kanan.",fontsize=13,color=INK,va="center")
save(fig,"f_clip_build.png")
# ---- three clipper types (one row: transfer + wave per type)
fig,axs=plt.subplots(1,6,figsize=(16,3.3),gridspec_kw={"width_ratios":[1,1.35]*3})
specs=[(None,0.7),(None,3.7),(-5.7,3.7)]
for k,(lo,hi) in enumerate(specs):
    yt=[v for v in [lo,hi] if v is not None]; lab=[("%.1f"%v).replace(".",",").replace("-","−") for v in yt]
    a=axs[2*k]; a.plot(vi,transfer(vi,lo,hi),color=E,lw=3); a.plot(vi,vi,color=MU,lw=1,ls=":")
    a.axhline(0,color=INK,lw=1); a.axvline(0,color=INK,lw=1); a.set_xlim(-11,11); a.set_ylim(-11,11); clean(a)
    a.set_xlabel("$v_I$",fontsize=13); a.set_ylabel("$v_O$",fontsize=13,labelpad=-2); a.set_yticks(yt); a.set_yticklabels(lab); a.set_xticks([])
    b=axs[2*k+1]; b.plot(tt,vin,color=MU,lw=1.5,ls="--"); b.plot(tt,transfer(vin,lo,hi),color=E,lw=3)
    b.axhline(0,color=INK,lw=1); b.set_xlim(0,2); b.set_ylim(-11,11); b.set_xticks([]); b.set_yticks([]); clean(b); b.spines["left"].set_visible(False)
    b.set_xlabel("waktu",fontsize=12)
fig.subplots_adjust(wspace=0.25); save(fig,"f_clip_abc.png")
# ---- clamper
T=1.0; t=np.linspace(0,4,2000); vi=np.where((t%1)<0.5,-6.0,4.0); vi[t<0.0]=0
vo_id=vi+6; vo_cv=vi+5.3
fig,ax=plt.subplots(figsize=(9,4.4))
ax.plot(t,vi,color=MU,lw=2,ls="--",label="$v_I$ (−6 V ... +4 V)"); ax.plot(t,vo_id,color=E,lw=3.2,label="$v_O$ ideal (0 ... +10 V)")
ax.plot(t,vo_cv,color=G,lw=1.8,ls="-.",label="$v_O$ dengan 0,7 V (−0,7 ... +9,3 V)")
ax.axhline(0,color=INK,lw=1)
ax.annotate("",xy=(1.75,10),xytext=(1.75,4),arrowprops=dict(arrowstyle="-|>",color=H,lw=2.2)); ax.text(1.8,7,"digeser +6 V\n($v_C$ = 6 V)",color=H,fontsize=13,weight="bold",va="center")
ax.set_ylim(-8,13.5); ax.set_xlim(0,4); ax.set_xticks([]); ax.set_ylabel("V"); clean(ax)
ax.legend(frameon=False,loc="upper center",ncol=3,fontsize=11.5,bbox_to_anchor=(0.5,1.1))
ax.set_yticks([-6,0,4,10])
save(fig,"f_clamp.png")
# ---- doubler from simulation
d=np.loadtxt("dbl.txt"); tm=d[:,0]*1e3
fig,ax=plt.subplots(figsize=(9,4.4))
ax.plot(tm,d[:,1],color=MU,lw=1.5,ls="--",label="$v_I$ (10 V puncak)"); ax.plot(tm,d[:,2],color=G,lw=1.8,label="$v_A$ (setelah clamper)"); ax.plot(tm,d[:,3],color=E,lw=3.2,label="$v_O$")
ax.axhline(0,color=INK,lw=1); ax.axhline(20,color=INK,lw=0.8,ls=":")
ax.text(12.1,20,"2$V_p$ = 20 V",va="center",fontsize=12); ax.text(12.1,d[-1,3]-1.3,"≈ 18,5 V",va="center",fontsize=12,color=E,weight="bold")
ax.set_xlim(0,12); ax.set_ylim(-12,23); ax.set_xlabel("waktu (ms)"); ax.set_ylabel("V"); clean(ax)
ax.legend(frameon=False,loc="upper center",ncol=3,fontsize=11.5,bbox_to_anchor=(0.5,1.13))
save(fig,"f_doubler.png")
