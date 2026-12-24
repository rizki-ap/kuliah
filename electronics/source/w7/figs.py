import sys; sys.path[:0]=['..','../sim']
from common import *
import numpy as np, re as RE_
from sp import run,data
VT=.0259; par=lambda *a:1/sum(1/x for x in a)
def cl(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
N39=".model 2N3904 NPN(IS=1E-14 VAF=100 BF=%d IKF=0.4 XTB=1.5 BR=4 CJC=4E-12 CJE=8E-12 RB=20 RC=0.1 RE=0.1 TR=250E-9 TF=350E-12 ITF=1 VTF=2 XTF=3)\n"
def des(b,re1,a,re2="2k"): return f"Vc cc 0 12\nR1 cc b 68k\nR2 b 0 22k\nRc cc c 4.7k\nQ1 c b e 2N3904\nRe1 e y {re1}\nRe2 y 0 {re2}\nCe y 0 330u\nVs s 0 DC 0 AC 1 SIN(0 {a} 1k)\nRs s x 1k\nC1 x b 10u\nC2 c o 10u\nRL o 0 10k\n"+N39%b
# signal chain
fig,ax=plt.subplots(figsize=(12,3.3)); lab=["tanpa beban,\nsumber ideal","dengan beban\n10 kΩ","dengan beban dan\nsumber 1 kΩ"]; v=[176.9,122.1,84.0]
ax.barh([2,1,0],v,color=[E,"#7BA9D1",H],height=.62)
for y,l,x in zip((2,1,0),lab,v): ax.text(-4,y,l,ha="right",va="center",fontsize=13); ax.text(x+2,y,f"{x:.0f}×",va="center",fontsize=17,weight="bold")
ax.text(160,.98,"hilang di $R_{out}$",fontsize=13,color=MU,va="center"); ax.text(160,-.02,"hilang di $R_{in}$",fontsize=13,color=MU,va="center"); ax.set_xlim(0,200); ax.axis("off"); save(fig,"f_chain.png")
# waveform CE bypassed
d=data(des(100,"0.001","5m").replace("2N3904 NPN(IS=1E-14","2N3904 NPN(IS=1E-14"),"tran 2u 62m 60m 2u",["v(x)*1000","v(o)"]); t=(d[:,0]-.06)*1e3
fig,axs=plt.subplots(2,1,figsize=(6.6,4.5),sharex=True); axs[0].plot(t,d[:,1],color=G,lw=3); axs[1].plot(t,d[:,2],color=E,lw=3)
axs[0].set_ylabel("$v_i$ (mV)"); axs[1].set_ylabel("$v_o$ (V)"); axs[1].set_xlabel("waktu (ms)"); axs[0].set_ylim(-5,5); axs[1].set_ylim(-.8,.6)
for a in axs: a.axhline(0,color=MU,lw=1); a.axvline(.25,color=H,lw=1.4,ls=":"); cl(a); a.set_xlim(0,2)
axs[0].text(.29,4.0,"masukan di puncak",fontsize=12,color=H); axs[1].text(.42,-.7,"keluaran di lembah: fase terbalik",fontsize=12,color=H); fig.subplots_adjust(hspace=.14); save(fig,"f_wave.png")
print("vi pk",d[:,1].max(),"vo pk",d[:,2].max(),d[:,2].min())
# Gv vs beta
B=np.linspace(50,300,100); g1=[];g2=[]
for b in B:
    Rth=par(68e3,22e3); IE=(12*22/90-.7)/(2e3+Rth/(b+1)); IC=IE*b/(b+1); re=VT/IE; ro=100/IC; gm=IC/VT
    r=par(Rth,b/gm); g1.append(gm*par(4.7e3,1e4,ro)*r/(r+1e3)); r=par(Rth,(b+1)*(re+200)); g2.append(b/(b+1)*par(4.7e3,1e4)/(re+200)*r/(r+1e3))
fig,ax=plt.subplots(figsize=(6.0,4.0)); ax.plot(B,g1,color=E,lw=3.2); ax.plot(B,g2,color=H,lw=3.2); ax.text(205,88,"$C_E$ penuh: 63 → 108",color=E,fontsize=13,weight="bold",ha="center"); ax.text(180,20,"$R_{E1}$ = 200 Ω: 12,1 → 13,2",color=H,fontsize=13,weight="bold",ha="center"); ax.set_xlim(50,300); ax.set_ylim(0,120); ax.set_xlabel("β"); ax.set_ylabel("|$G_v$| (V/V)"); cl(ax); save(fig,"f_gvbeta.png")
# distortion compare at ~2Vpp
fig,axs=plt.subplots(1,2,figsize=(7.6,3.6),sharey=True)
for ax,(r1,a,l,c) in zip(axs,(("0.001","10.2m","tanpa $R_{E1}$",H),("39","24m","$R_{E1}$ = 39 Ω",G))):
    n=des(200,r1,a); d=data(n,"tran 2u 62m 60m 2u",["v(o)"]); r=run(n,"tran 2u 60m 40m 2u\nfourier 1k v(o)"); thd=float(RE_.search(r"THD:\s*([\d.eE+-]+)",r["_"]).group(1)); t=(d[:,0]-.06)*1e3
    print(r1,a,"THD",thd,d[:,1].max(),d[:,1].min()); A=(d[:,1].max()-d[:,1].min())/2; ax.plot(t,d[:,1],color=E,lw=3); ax.plot(t,-A*np.sin(2*np.pi*t),color=INK,lw=1.6,ls="--"); ax.set_title(l+f"\ndistorsi {thd:.1f}%".replace(".",","),fontsize=13.5,weight="bold",color=c); ax.set_xlabel("waktu (ms)"); ax.set_xlim(0,2); ax.axhline(0,color=MU,lw=.8); cl(ax)
axs[0].set_ylabel("$v_o$ (V)"); axs[1].text(1.0,-1.45,"garis putus: sinus murni",fontsize=11,ha="center",color=INK); axs[0].set_ylim(-1.6,1.4); fig.subplots_adjust(wspace=.08); save(fig,"f_thd.png")
# buffer
fig,ax=plt.subplots(figsize=(5.6,3.6)); b=ax.bar(["langsung","lewat CC"],[9.1,73.7],color=[H,G],width=.55); [ax.text(i,v+2,f"{v:.0f}%",ha="center",fontsize=18,weight="bold") for i,v in enumerate((9.1,73.7))]; ax.set_ylim(0,100); ax.set_ylabel("sinyal yang sampai ke beban"); ax.set_yticks([0,50,100]); ax.set_yticklabels(["0","50%","100%"]); cl(ax); save(fig,"f_buffer.png")
# AC/DC load line
fig,ax=plt.subplots(figsize=(7.0,4.5)); ICq,VQ=1.07,4.76; v=np.linspace(0,12.5,300)
for k in (.75,1.07,1.4,1.75,2.1): ax.plot(v,k*(1-np.exp(-v/.09)),color="#B9CDE2",lw=1.6)
ax.plot([0,12],[12/6.74,0],color=MU,lw=2,ls="--"); rl=par(4.7,10)+.039; ax.plot([VQ-(2.4-ICq)*rl,VQ+ICq*rl],[2.4,0],color=E,lw=3.4); ax.plot(VQ,ICq,"o",ms=12,color=INK,zorder=6); ax.text(VQ+.2,ICq+.1,"Q",fontsize=16,weight="bold")
ax.text(8.9,.62,"garis beban DC",fontsize=12.5,color=MU); ax.text(1.75,2.15,"garis beban AC\nlebih curam: $R_C ∥ R_L$",fontsize=12.5,color=E,weight="bold")
vmax=VQ+ICq*rl; ax.annotate("",xy=(VQ,.17),xytext=(vmax,.17),arrowprops=dict(arrowstyle="<->",color=H,lw=2.2)); ax.text(VQ+1.1,.22,"3,4 V ke\ncut-off",fontsize=11,color=H,ha="center",weight="bold"); ax.annotate("",xy=(.3,.17),xytext=(VQ,.17),arrowprops=dict(arrowstyle="<->",color=G,lw=2.2)); ax.text(2.5,.22,"≈ 4,5 V ke\nsaturasi",fontsize=11.5,color=G,ha="center",weight="bold"); ax.plot([VQ,VQ],[0,ICq],color=INK,lw=1,ls=":")
ax.set_xlim(0,12.6); ax.set_ylim(0,2.5); ax.set_xlabel("$v_{CE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); cl(ax); save(fig,"f_swing.png"); print("swing",ICq*rl)
# freq
fig,ax=plt.subplots(figsize=(6.6,3.7))
for b,c in ((100,H),(200,E),(300,G)): d=data(des(b,39,"20m"),"ac dec 40 1 100meg",["mag(v(o)/v(x))"]); ax.semilogx(d[:,0],d[:,1],color=c,lw=2.8,label=f"β = {b}")
ax.axhspan(45,55,color="#D7EEDF",lw=0,zorder=0); ax.text(3e4,55.8,"spesifikasi 50 ± 10%",fontsize=11.5,color=G,ha="center"); ax.set_xlabel("frekuensi (Hz)"); ax.set_ylabel("|$A_v$| (V/V)"); ax.set_ylim(0,63); ax.set_xlim(1,1e8); ax.set_xticks([1,100,1e4,1e6,1e8]); ax.set_xticklabels(["1","100","10 k","1 M","100 M"]); cl(ax); ax.legend(frameon=False,loc="lower center",fontsize=12); save(fig,"f_freq.png")
# title
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41"); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,10); ax.set_ylim(0,13.8); ax.axis("off"); W="#CADCFC"
from matplotlib.patches import Polygon
ax.add_patch(Polygon([(3.4,9.2),(3.4,4.6),(6.9,6.9)],closed=True,fc="#22344F",ec=W,lw=5)); ax.plot([.4,3.4],[6.9,6.9],color=W,lw=4); ax.plot([6.9,9.7],[6.9,6.9],color=W,lw=4)
x=np.linspace(.4,3.0,300); ax.plot(x,8.0+.35*np.sin((x-.4)/2.6*4*np.pi),color="#7FB3E6",lw=4); x=np.linspace(6.6,9.7,300); ax.plot(x,10.4-2.0*np.sin((x-6.6)/3.1*4*np.pi),color="#FF6B4A",lw=6); ax.text(4.45,6.9,"−50",color="#F2C230",fontsize=27,weight="bold",ha="center",va="center"); fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
