import sys; sys.path[:0]=['..','../sim']
from common import *
import numpy as np
from sp import run,data
PU="#7A3E9D"; VT=.0259
def cl(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
Q=".model QK NPN(Is=1.83f Bf=%g Br=1 Vaf=%g)\n"
# load line with beta
fig,ax=plt.subplots(figsize=(6.8,4.4)); ib=47.1
for b,c in ((50,G),(100,E),(150,H)):
    d=data(f"Ib 0 b {ib}u\nVc c 0 1\nQ1 c b 0 QK\n"+Q%(b,1e6),"dc Vc 0 12 0.02",["-i(Vc)*1000"]); ax.plot(d[:,0],d[:,1],color=c,lw=2.6); ax.text(12.15,d[-1,1],f"β = {b}",color=c,va="center",fontsize=13,weight="bold")
ax.plot([0,12],[12/2.2,0],color=INK,lw=2.4,ls="--"); ax.text(8.3,1.85,"garis beban\n$V_{CC} − I_C R_C$",fontsize=12,ha="left",va="bottom") if False else ax.annotate("garis beban",xy=(9.6,1.09),xytext=(4.6,.7),arrowprops=dict(arrowstyle="->",color=INK),fontsize=12.5)
for v,i,l,dx,dy in ((6.82,2.354,"Q: 6,8 V",.25,.18),(1.64,4.708,"Q: 1,6 V",.25,.12),(.12,5.4,"jenuh",.35,.35)): ax.plot(v,i,"o",ms=11,color=INK,zorder=5); ax.text(v+dx,i+dy,l,fontsize=12.5,weight="bold")
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.set_xlabel("$v_{CE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); cl(ax); ax.set_xticks(range(0,13,2)); save(fig,"f_loadline.png")
# distortion (quasi static)
d=data("Ib 0 b 0\nVc cc 0 12\nRc cc c 4.7k\nQ1 c b 0 QK\n"+Q%(100,1e6),"dc Ib 0 40u 0.1u",["v(c)"]); t=np.linspace(0,2,600)
fig,axs=plt.subplots(1,3,figsize=(12,3.6),sharey=True)
for ax,(iq,t0,c) in zip(axs,((3.5,"Q terlalu dekat cut-off",H),(12.8,"Q di tengah",G),(22,"Q terlalu dekat saturasi",H))):
    ib=iq+10*np.sin(2*np.pi*t); v=np.where(ib>0,np.interp(ib,d[:,0]*1e6,d[:,1]),12); ax.plot(t,v,color=E,lw=3); ideal=12-4.7*.1*ib; ax.plot(t,ideal,color=MU,lw=1.4,ls=":"); vq=12-.47*iq; ax.axhline(vq,color=INK,lw=1.2,ls="--"); ax.axhspan(-6,.25,color="#FBE3D6",lw=0); ax.axhspan(12,18,color="#E3E8EE",lw=0)
    ax.set_title(t0+"\n$V_{CEQ}$ = "+f"{vq:.1f} V".replace(".",","),fontsize=13.5,weight="bold",color=c); ax.set_ylim(-3.2,15.2); ax.set_xlim(0,2); ax.set_xticks([]); ax.set_xlabel("waktu"); cl(ax); ax.plot(0,vq,"o",ms=8,color=INK,clip_on=False,zorder=6)
axs[0].set_ylabel("$v_{CE}$ (V)"); axs[0].text(1,2.6,"terpotong di 12 V: cut-off",fontsize=12.5,color=H,ha="center"); axs[2].text(1,9,"terpotong di 0,2 V: saturasi",fontsize=12.5,color=H,ha="center"); fig.subplots_adjust(wspace=.06); save(fig,"f_dist.png")
# sensitivity
fig,ax=plt.subplots(figsize=(7.2,4.5)); B=np.linspace(50,300,200); a=lambda b:b/(b+1)
F={"resistor basis ($I_B$ tetap)":(lambda b:b*11.3/1130,H),"resistor emitor":(lambda b:b*11.3/(930+(b+1)*2),"#C97B2A"),"umpan balik kolektor":(lambda b:a(b)*11.3/(4.7+430/(b+1)),PU),"pembagi tegangan":(lambda b:a(b)*2.2333/(2+16.62/(b+1)),E),"catu ganda / sumber arus":(lambda b:a(b)*4.3/(4.3+10/(b+1)),G)}
for l,(f,c) in F.items(): y=f(B); ax.plot(B,y/f(100.)*1.0,color=c,lw=3,label=l)
ax.axvline(100,color=MU,lw=1.2,ls=":"); ax.axhspan(.9,1.1,color="#D7EEDF",lw=0,zorder=0); ax.text(298,1.115,"±10%",fontsize=12,color=G,ha="right"); ax.set_xlim(50,300); ax.set_ylim(.4,3.1); ax.set_xlabel("β"); ax.set_ylabel("$I_C$ relatif terhadap β = 100"); cl(ax); ax.legend(frameon=True,facecolor="white",edgecolor="none",framealpha=1,fontsize=12,loc="upper left"); save(fig,"f_sens.png")
# tangent gm
fig,ax=plt.subplots(figsize=(6.6,4.4)); v=np.linspace(.62,.735,300); i=np.exp((v-.7)/VT); ax.plot(v*1e3,i,color=E,lw=3.2); g=1/VT; vv=np.linspace(.676,.73,10); ax.plot(vv*1e3,1+g*(vv-.7),color=H,lw=2.6,ls="--"); ax.plot(700,1,"o",ms=12,color=INK,zorder=5); ax.text(697,1.18,"Q",fontsize=16,weight="bold",ha="right")
ax.text(664,2.35,"kemiringan di Q\n$g_m$ = $I_C/V_T$ = 38,6 mS",fontsize=13.5,color=H,ha="center",weight="bold"); ax.annotate("",xy=(722,1.85),xytext=(684,2.2),arrowprops=dict(arrowstyle="->",color=H))
ax.annotate("",xy=(710,0.06),xytext=(690,0.06),arrowprops=dict(arrowstyle="<->",color=G,lw=2)); ax.text(700,.14,"$v_{be}$",color=G,fontsize=14,ha="center"); ax.annotate("",xy=(626,1.386),xytext=(626,.614),arrowprops=dict(arrowstyle="<->",color=G,lw=2)); ax.text(629,1.0,"$i_c$",color=G,fontsize=14,va="center")
for x,y in ((690,.614),(710,1.386)): ax.plot([x,x],[0,y],color=G,lw=1,ls=":"); ax.plot([620,x],[y,y],color=G,lw=1,ls=":")
ax.set_xlim(620,736); ax.set_ylim(0,3.4); ax.set_xlabel("$v_{BE}$ (mV)"); ax.set_ylabel("$i_C$ (mA)"); cl(ax); save(fig,"f_gm.png")
# small vs large signal
fig,axs=plt.subplots(1,2,figsize=(7.4,3.7)); t=np.linspace(0,2,500)
for ax,a_,ttl,c in ((axs[0],.005,"amplitudo $v_{be}$ = 5 mV",G),(axs[1],.040,"amplitudo $v_{be}$ = 40 mV",H)):
    s=np.sin(2*np.pi*t)*a_; ax.plot(t,np.exp(s/VT),color=E,lw=3,label="$i_C$ sebenarnya"); ax.plot(t,1+s/VT,color=INK,lw=1.8,ls="--",label="model linier"); ax.set_title(ttl,fontsize=13,weight="bold",color=c); ax.set_xticks([]); ax.set_xlabel("waktu"); cl(ax)
axs[0].set_ylim(.7,1.4); axs[1].set_ylim(-1,7.2); axs[0].set_ylabel("$i_C$ (mA)"); axs[1].legend(frameon=False,fontsize=11,loc="upper right",bbox_to_anchor=(1.03,1.0)); fig.subplots_adjust(wspace=.22); save(fig,"f_small.png")
# title
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41"); ax=fig.add_axes([.12,.2,.78,.55]); ax.set_facecolor("#1B2A41"); v=np.linspace(0,10,400); W="#CADCFC"
for k in range(1,7): ax.plot(v,k*(1+v/60)*(1-np.exp(-v/.25)),color="#7FB3E6",lw=2.6,alpha=.45+.08*k)
ax.plot([0,10],[7.4,0],color="#F2C230",lw=3.5); ax.plot(5.05,3.68-.02,"o",ms=22,color="#FF6B4A",zorder=6); ax.text(5.5,4.25,"Q",color="#FF8A6B",fontsize=30,weight="bold")
for s in ax.spines.values(): s.set_color(W); s.set_linewidth(2)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(0,10.5); ax.set_ylim(0,8); ax.set_xlabel("$v_{CE}$",color=W,fontsize=18); ax.set_ylabel("$i_C$",color=W,fontsize=18); fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
