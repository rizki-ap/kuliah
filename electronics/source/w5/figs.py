import sys; sys.path[:0]=['..','../sim']
from common import *
import numpy as np, os
from sp import run,data
PU="#7A3E9D"; OR="#C97B2A"
def cl(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
Q=".model QK NPN(Is=1.83f Bf=%d Br=1 Vaf=%g)\n"
# structure
fig,axs=plt.subplots(1,2,figsize=(12,3.5))
for ax,(t,cols,labs) in zip(axs,(("npn",("#9DBFE3",PFILL,NFILL),("n⁺","p","n")),("pnp",("#F2B79B",NFILL,PFILL),("p⁺","n","p")))):
    ax.set_xlim(-0.6,10.6); ax.set_ylim(-1.3,4.3); ax.axis("off")
    for x0,w,c,l,n in ((0.8,3.0,cols[0],labs[0],"emitor"),(3.8,0.9,cols[1],labs[1],"basis"),(4.7,4.5,cols[2],labs[2],"kolektor")):
        ax.add_patch(Rectangle((x0,0.6),w,2.2,fc=c,ec=INK,lw=2)); ax.text(x0+w/2,1.7,l,ha="center",va="center",fontsize=20,weight="bold"); ax.text(x0+w/2,3.1,n,ha="center",fontsize=13)
    ax.plot([-0.2,0.8],[1.7,1.7],color=INK,lw=2.4); ax.plot([9.2,10.2],[1.7,1.7],color=INK,lw=2.4); ax.plot([4.25,4.25],[0.6,-0.3],color=INK,lw=2.4)
    ax.text(-0.45,1.7,"E",fontsize=16,weight="bold",ha="center",va="center"); ax.text(10.42,1.7,"C",fontsize=16,weight="bold",ha="center",va="center"); ax.text(4.25,-0.7,"B",fontsize=16,weight="bold",ha="center",va="center")
    ax.text(2.3,0.15,"doping berat\n~10¹⁹ cm⁻³",ha="center",va="top",fontsize=11.5,color=MU); ax.text(7.0,0.15,"doping ringan, luas\n~10¹⁵–10¹⁶ cm⁻³",ha="center",va="top",fontsize=11.5,color=MU); ax.text(4.25,3.75,"",fontsize=8)
    ax.text(5,4.0,t,ha="center",fontsize=17,weight="bold",color=E if t=="npn" else H)
fig.subplots_adjust(wspace=.05); save(fig,"f_struct.png")
# carriers active
fig,ax=plt.subplots(figsize=(8.0,4.7)); ax.set_xlim(-1.3,13.3); ax.set_ylim(-3.6,5.2); ax.axis("off")
for x0,w,c,l,n in ((0,4.0,"#9DBFE3","n⁺","emitor"),(4.6,1.5,PFILL,"p","basis"),(7.6,4.4,NFILL,"n","kolektor")):
    ax.add_patch(Rectangle((x0,0),w,3.4,fc=c,ec=INK,lw=2)); ax.text(x0+w/2,3.65,n,ha="center",fontsize=12.5); ax.text(x0+.55 if n!="basis" else x0+w/2,3.0 if n!="basis" else .35,l,fontsize=15,weight="bold",ha="center",va="center")
for x0,w in ((4.0,.6),(6.1,1.5)): ax.add_patch(Rectangle((x0,0),w,3.4,fc="white",ec=INK,lw=1.4,ls="--"))
rng=np.random.default_rng(4)
for y in (.7,1.35,2.0,2.65):
    for x in (.7,1.5,2.3,3.1): elec(ax,x+rng.uniform(-.15,.15),y,.16)
arrow(ax,3.3,2.33,8.9,2.33,E,lw=5,ms=26); arrow(ax,3.3,1.67,8.9,1.67,E,lw=5,ms=26); arrow(ax,3.3,1.0,5.2,1.0,E,lw=2,ms=14); hole(ax,5.5,1.0,.17); arrow(ax,5.2,.62,3.0,.62,H,lw=1.8,ms=14)
ax.text(10.4,2.0,"≈ 99%\nsampai di\nkolektor",ha="center",va="center",fontsize=13,color=E,weight="bold")
ax.annotate("sebagian kecil\nberekombinasi",xy=(5.45,.8),xytext=(8.4,.55),fontsize=11.5,color=MU,arrowprops=dict(arrowstyle="->",color=MU),va="center") if False else None
ax.text(3.0,4.55,"J$_{BE}$ maju\n(bukit rendah)",ha="center",fontsize=12,color=G,weight="bold"); ax.text(8.3,4.55,"J$_{BC}$ mundur\n(medan kuat)",ha="center",fontsize=12,color=PU,weight="bold")
arrow(ax,3.6,4.45,4.25,3.45,G,lw=1.6,ms=12); arrow(ax,7.6,4.45,6.95,3.45,PU,lw=1.6,ms=12)
for x,l in ((0,"E"),(5.35,"B"),(12,"C")): pass
ax.plot([0,-.7,-.7],[1.7,1.7,-1.2],color=INK,lw=2); ax.plot([12,12.7,12.7],[1.7,1.7,-1.2],color=INK,lw=2); ax.plot([5.35,5.35],[0,-1.2],color=INK,lw=2); ax.plot([-.7,2.0],[-1.2,-1.2],color=INK,lw=2); ax.plot([2.4,8.6],[-1.2,-1.2],color=INK,lw=2); ax.plot([9.0,12.7],[-1.2,-1.2],color=INK,lw=2)
for xc,v in ((2.2,"$V_{BE}$ ≈ 0,7 V"),(8.8,"$V_{CB}$ > 0")):
    ax.plot([xc-.2,xc-.2],[-1.45,-.95],color=INK,lw=5); ax.plot([xc+.2,xc+.2],[-1.75,-.65],color=INK,lw=2.6); ax.text(xc+.5,-.75,"+",fontsize=15,weight="bold",ha="center"); ax.text(xc-.5,-.75,"−",fontsize=15,weight="bold",ha="center"); ax.text(xc,-2.35,v,ha="center",fontsize=13)
arrow(ax,-.7,-.9,-.7,.9,G,lw=2.4) if False else None
ax.text(-1.25,.35,"$I_E$",fontsize=15,color=G,ha="right"); arrow(ax,-1.0,1.4,-1.0,-.7,G,lw=2.4); ax.text(13.25,.35,"$I_C$",fontsize=15,color=H,ha="left"); arrow(ax,13.0,-.7,13.0,1.4,H,lw=2.4); ax.text(5.65,-.65,"$I_B$ (kecil)",fontsize=13,color=E); arrow(ax,5.1,-1.05,5.1,-.1,E,lw=2)
ax.set_xlim(-1.9,14.1); ax.set_ylim(-2.8,5.5); save(fig,"f_carriers.png")
# band diagram
fig,axs=plt.subplots(1,2,figsize=(12,3.9)); x=np.linspace(0,12,900)
sg=lambda u,w:.5+.5*np.tanh(u/w)
for ax,t,h1,h2 in ((axs[0],"Tanpa bias",1.5,1.5),(axs[1],"Mode aktif",.55,2.9)):
    Ec=3.0+h1*sg(x-4,.28)-h2*sg(x-6.4,.42); Ev=Ec-2.2
    ax.plot(x,Ec,color=E,lw=3); ax.plot(x,Ev,color=INK,lw=2.4); ax.axis("off"); ax.set_ylim(-3.2,6.0); ax.set_xlim(-.3,12.8)
    ax.plot([.6,1.2,1.8,2.4,3.0],[3.25]*5,"o",ms=11,color=E); ax.text(12.15,Ec[-1],"$E_C$",color=E,fontsize=14,va="center"); ax.text(12.15,Ev[-1],"$E_V$",fontsize=14,va="center")
    for xx,l in ((1.8,"emitor (n)"),(5.2,"basis (p)"),(9.4,"kolektor (n)")): ax.text(xx,-2.9,l,ha="center",fontsize=12.5)
    ax.set_title(t,fontsize=15,weight="bold")
    if h1<1:
        arrow(ax,2.9,3.95,5.2,3.95,E,lw=3); ax.annotate("",xy=(8.6,Ec[650]+.35),xytext=(5.8,3.9),arrowprops=dict(arrowstyle="-|>",color=E,lw=3,connectionstyle="arc3,rad=-.25",mutation_scale=18))
        ax.text(3.7,4.6,"bukit rendah: elektron naik",fontsize=12,color=G,ha="center",weight="bold"); ax.text(9.9,3.1,"lalu jatuh ke\nkolektor",fontsize=12,color=PU,ha="center",weight="bold"); ax.plot([8.8,9.5,10.2],[Ec[-1]+.25]*3,"o",ms=11,color=E)
    else: ax.text(5.2,5.0,"bukit tinggi: hampir tidak ada yang lewat",fontsize=12,color=H,ha="center",weight="bold"); ax.plot([8.4,9.2,10,10.8],[Ec[-1]+.25]*4,"o",ms=11,color=E)
fig.subplots_adjust(wspace=.02); save(fig,"f_band.png")
# hfe
fig,ax=plt.subplots(figsize=(6.4,4.2)); ic=np.logspace(-2,2.3,300); hf=200/(1+(0.02/ic)**.5)/(1+(ic/70)**1.6); ax.semilogx(ic,hf,color=E,lw=3.2,label="tipikal (skematis)")
xx=[.1,1,10,50,100]; yy=[40,70,100,60,30]; ax.plot(xx,yy,"v",ms=11,color=H,label="minimum di datasheet 2N3904"); ax.plot([10],[300],"^",ms=11,color=G,label="maksimum pada 10 mA")
ax.plot([10,10],[100,300],color=MU,lw=1.4,ls=":"); ax.text(11.5,235,"sebaran 3×\nantar komponen",fontsize=12,color=INK); [ax.text(a*1.15,b-17,str(b),fontsize=11.5,color=H) for a,b in zip(xx,yy)]
ax.set_xticks([.01,.1,1,10,100]); ax.set_xticklabels(["0,01","0,1","1","10","100"]); ax.set_ylim(0,390); ax.set_xlabel("$I_C$ (mA)"); ax.set_ylabel("β ($h_{FE}$)"); cl(ax); ax.legend(frameon=False,loc="upper left",fontsize=11.5); save(fig,"f_hfe.png")
# output characteristics (SPICE)
fig,ax=plt.subplots(figsize=(7.4,4.7)); ax.axvspan(0,.3,color="#FBE3D6",lw=0); ax.axhspan(0,.12,color="#E3E8EE",lw=0)
for ib in (10,20,30,40,50):
    d=data(f"Ib 0 b {ib}u\nVc c 0 1\nQ1 c b 0 QK\n"+Q%(100,60),"dc Vc 0 10 0.02",["-i(Vc)*1000"]); ax.plot(d[:,0],d[:,1],color=E,lw=2.8); ax.text(10.1,d[-1,1],f"{ib} µA",va="center",fontsize=12,color=E)
ax.text(10.1,6.55,"$I_B$ =",fontsize=12.5,color=E) if False else ax.text(10.05,6.45,"$I_B$",fontsize=13,color=E,weight="bold")
ax.text(5,2.55 if False else .55,"AKTIF: $I_C$ ≈ β·$I_B$",fontsize=14,weight="bold",ha="center",color=G); ax.annotate("SATURASI\n$V_{CE}$ < 0,3 V",xy=(.18,3.4),xytext=(1.0,5.7),fontsize=12.5,color=H,weight="bold",arrowprops=dict(arrowstyle="->",color=H)); ax.annotate("CUT-OFF: $I_C$ ≈ 0",xy=(7.6,.05),xytext=(7.0,-0.0),fontsize=1) if False else ax.text(8.2,.17,"CUT-OFF ($I_B$ = 0)",fontsize=11.5,color=MU,ha="center",weight="bold")
ax.set_xlim(0,11.2); ax.set_ylim(0,6.9); ax.set_xlabel("$v_{CE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); cl(ax); save(fig,"f_out.png")
# early
fig,ax=plt.subplots(figsize=(6.4,3.8)); v=np.linspace(-60,20,10)
for i0 in (1,2,3,4): 
    ax.plot([-60,0],[0,i0],color=MU,lw=1.3,ls="--"); vv=np.linspace(0,20,300); ax.plot(vv,i0*(1+vv/60)*(1-np.exp(-vv/.15)),color=E,lw=2.8)
ax.plot([-60],[0],"o",ms=9,color=H); ax.text(-60,.35,"−$V_A$",fontsize=15,color=H,ha="center",weight="bold"); ax.axvline(0,color=INK,lw=1); ax.text(-32,3.6,"semua garis bertemu\ndi satu titik",fontsize=12,ha="center",color=MU); ax.annotate("kemiringan = 1/$r_o$",xy=(12,4.75),xytext=(-22,5.1),fontsize=12,color=G,ha="center",arrowprops=dict(arrowstyle="->",color=G))
ax.set_xlim(-68,21); ax.set_ylim(0,5.9); ax.set_xlabel("$v_{CE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); ax.set_xticks([-60,0,10,20]); ax.set_xticklabels(["−60","0","10","20"]); cl(ax); save(fig,"f_early.png")
# iC-vBE
fig,ax=plt.subplots(figsize=(5.8,4.0)); VT=.0259; Is=1e-3/np.exp(.7/VT); v=np.linspace(.4,.78,400)
for dT,c,l in ((0,E,"25 °C"),(50,H,"75 °C")): ax.plot(v,np.minimum(Is*np.exp((v+.002*dT)/VT)*1e3,12),color=c,lw=3,label=l)
ax.plot([.7],[1],"o",ms=9,color=INK); ax.annotate("1 mA pada 0,7 V",xy=(.7,1),xytext=(.42,3.0),fontsize=12.5,arrowprops=dict(arrowstyle="->",color=INK)); ax.annotate("",xy=(.642,5),xytext=(.742,5),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.6)); ax.text(.53,5.6,"−2 mV/°C",fontsize=12.5)
ax.set_xlim(.4,.8); ax.set_ylim(0,9); ax.set_xlabel("$v_{BE}$ (V)"); ax.set_ylabel("$i_C$ (mA)"); cl(ax); ax.legend(frameon=False,loc="upper left"); save(fig,"f_icvbe.png")
# beta variation, VC
B=list(range(20,301,5)); vc=[]
for b in B: vc.append(run("Vc cc 0 10\nVb bb 0 5\nRb bb b 100k\nRc cc c 2k\nQ1 c b 0 QK\n"+Q%(b,1e6),"op\nprint v(c)")["v(c)"])
fig,ax=plt.subplots(figsize=(5.9,3.9)); ax.plot(B,vc,color=E,lw=3.2); ax.axvspan(114,300,color="#FBE3D6",lw=0,alpha=.8); ax.text(207,4.6,"saturasi:\n$I_C$ berhenti\nmengikuti β·$I_B$",ha="center",fontsize=12.5,color=H,weight="bold"); ax.text(62,.55,"aktif",fontsize=13,color=G,weight="bold",ha="center")
for b,y in ((100,1.4),): ax.plot(b,y,"o",ms=9,color=INK); ax.annotate("β = 100\n1,4 V",xy=(b,y),xytext=(28,3.0),fontsize=12,arrowprops=dict(arrowstyle="->",color=INK))
ax.set_xlim(20,300); ax.set_ylim(0,9); ax.set_xlabel("β"); ax.set_ylabel("$V_C$ (V)"); cl(ax); save(fig,"f_beta.png")
# VTC
d=np.loadtxt("../sim/vtc.txt"); fig,ax=plt.subplots(figsize=(6.6,4.5)); ax.axvspan(0,.6,color="#E3E8EE",lw=0); ax.axvspan(.6,1.22,color="#D7EEDF",lw=0); ax.axvspan(1.22,2.5,color="#FBE3D6",lw=0); ax.plot(d[:,0],d[:,1],color=E,lw=3.4)
for x,t,c in ((.3,"cut-off",MU),(.91,"aktif",G),(1.86,"saturasi",H)): ax.text(x,5.35,t,ha="center",fontsize=13,weight="bold",color=c)
ax.text(.06,4.55,"saklar terbuka",fontsize=11.5,color=INK) ; ax.text(1.86,.45,"saklar tertutup: 0,1–0,2 V",fontsize=11.5,ha="center"); ax.annotate("kemiringan ≈ −9\n(penguat)",xy=(.95,2.65),xytext=(1.35,3.1),fontsize=12.5,color=G,arrowprops=dict(arrowstyle="->",color=G))
ax.set_xlim(0,2.5); ax.set_ylim(0,5.8); ax.set_xlabel("$v_I$ (V)"); ax.set_ylabel("$v_O$ (V)"); cl(ax); save(fig,"f_vtc.png")
# pinout
from matplotlib.patches import FancyBboxPatch, Wedge
fig,axs=plt.subplots(1,3,figsize=(9.6,3.7))
for ax,(n,p,note) in zip(axs,(("2N3904\nPN2222A","EBC","E  B  C"),("BC547\nP2N2222A","CBE","C  B  E"),("BD139\n(TO-126)","ECB",""))):
    ax.set_xlim(0,6); ax.set_ylim(-3.2,6.0); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(FancyBboxPatch((1.0,2.2),4.0,2.9,boxstyle="round,pad=0.02,rounding_size=.18",fc="#2B2F36",ec=INK)); ax.text(3,3.65,n,ha="center",va="center",color="white",fontsize=13,weight="bold")
    for k,l in enumerate(p): x=1.8+1.2*k; ax.add_patch(Rectangle((x-.12,-1.2),.24,3.4,fc="#A9B2BC",ec="none")); ax.text(x,-1.9,l,ha="center",va="center",fontsize=17,weight="bold",color={"E":G,"B":E,"C":H}[l]); ax.text(x,-2.75,str(k+1),ha="center",va="center",fontsize=11.5,color=MU)
fig.subplots_adjust(wspace=.02); save(fig,"f_pin.png")
# title
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41"); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,10); ax.set_ylim(0,13.8); ax.axis("off")
ax.add_patch(Circle((5.2,7),2.6,fc="#22344F",ec="#7FB3E6",lw=4)); W="#CADCFC"; ax.plot([4.3,4.3],[5.3,8.7],color=W,lw=9); ax.plot([1.0,4.3],[7,7],color=W,lw=4.5); ax.plot([4.3,6.4,6.4],[7.6,8.9,12.2],color=W,lw=4.5); ax.plot([4.3,6.4,6.4],[6.4,5.1,1.8],color=W,lw=4.5)
ax.annotate("",xy=(6.35,5.12),xytext=(4.9,6.02),arrowprops=dict(arrowstyle="-|>",color="#F2C230",lw=4.5,mutation_scale=34)); 
ax.annotate("",xy=(3.1,7.55),xytext=(1.2,7.55),arrowprops=dict(arrowstyle="-|>",color="#7FB3E6",lw=2.5,mutation_scale=18)); ax.annotate("",xy=(7.4,9.6),xytext=(7.4,12.2),arrowprops=dict(arrowstyle="-|>",color="#FF6B4A",lw=9,mutation_scale=46))
ax.text(1.2,7.9,"$I_B$",color="#7FB3E6",fontsize=17); ax.text(7.9,10.8,"$I_C$ = β$I_B$",color="#FF8A6B",fontsize=17); fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
