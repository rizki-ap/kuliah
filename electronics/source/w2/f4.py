from common import *
import numpy as np
VT=0.0259; Is=1e-3/np.exp(0.7/VT)
def clean(ax):
    for s in ["top","right"]: ax.spines[s].set_visible(False)
# ---------- full I-V (different scales)
fig,ax=plt.subplots(figsize=(9,5.6)); ax.axis("off")
ax.set_xlim(-5.2,4.6); ax.set_ylim(-3.6,4.6)
ax.annotate("",xy=(4.5,0),xytext=(-5.1,0),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.6))
ax.annotate("",xy=(0,4.5),xytext=(0,-3.5),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.6))
ax.text(4.5,-0.35,"$v_D$",fontsize=15); ax.text(0.12,4.35,"$i_D$",fontsize=15)
v=np.linspace(0,0.8,300); i=Is*(np.exp(v/VT)-1)*1e3
xd=v/0.8*4; yd=np.clip(i/10*4,None,4.3); m=i/10*4<=4.3
ax.plot(xd[m],yd[m],color=E,lw=3)
# reverse: -Is (exaggerated) then breakdown at -VZK
xr=np.linspace(-3.4,0,50); ax.plot(xr,-0.18*(1-np.exp(xr*8)),color=H,lw=3)
yb=np.linspace(-0.18,-3.3,50); ax.plot(-3.4-0.08*(yb+0.18)**2/3,yb,color="#7A3E9D",lw=3)
for xx,t in [(0.5/0.8*4,"0,5"),(0.7/0.8*4,"0,7")]:
    ax.plot([xx,xx],[-0.08,0.08],color=INK,lw=1.5); ax.text(xx,-0.4,t,ha="center",fontsize=12)
ax.plot([-3.4,-3.4],[-0.08,0.08],color=INK,lw=1.5); ax.text(-3.4,0.25,"$-V_{ZK}$",ha="center",fontsize=13)
ax.text(-0.9,-0.6,"$-I_S$ (nA)",ha="center",fontsize=13,color=H)
ax.text(2.4,3.6,"daerah maju\n$v_D > 0$",fontsize=14,color=E,weight="bold")
ax.text(-2.9,0.85,"daerah mundur\n$-V_{ZK} < v_D < 0$",fontsize=14,color=H,weight="bold")
ax.text(-3.0,-2.6,"daerah\nbreakdown",fontsize=14,color="#7A3E9D",weight="bold")
ax.text(0.9,-2.9,"Catatan: skala tiap kuadran berbeda.\nmaju: mA dan ±0,1 V; mundur: nA dan volt;\nbreakdown: puluhan volt.",fontsize=11.5,color=MU)
save(fig,"f_iv_full.png")
# ---------- linear vs log
fig,(a1,a2)=plt.subplots(1,2,figsize=(12,4.6))
v=np.linspace(0,0.8,400); i=Is*(np.exp(v/VT)-1)
a1.plot(v,i*1e3,color=E,lw=3); a1.set_ylim(0,10); a1.set_xlim(0,0.8)
a1.set_xlabel("$v_D$ (V)"); a1.set_ylabel("$i_D$ (mA)"); a1.set_title("Skala linear",fontsize=15,weight="bold"); clean(a1)
a1.axvspan(0,0.5,color="#F4F6F9"); a1.text(0.25,5,"arus \"tampak nol\"\n(padahal tidak)",ha="center",fontsize=12.5,color=MU)
a1.annotate("tampak \"menyala\"\n±0,6–0,7 V",xy=(0.735,2),xytext=(0.36,8),fontsize=12.5,arrowprops=dict(arrowstyle="->",color=INK))
v2=np.linspace(0.3,0.8,300); i2=Is*np.exp(v2/VT)
a2.semilogy(v2,i2*1e3,color=E,lw=3); a2.set_xlim(0.3,0.8); a2.set_ylim(1e-6,1e2)
a2.set_xlabel("$v_D$ (V)"); a2.set_ylabel("$i_D$ (mA)"); a2.set_title("Skala logaritmik",fontsize=15,weight="bold"); clean(a2); a2.grid(True,which="major",alpha=0.25)
v1=VT*np.log(1e-3*1e-3/Is); v0=VT*np.log(1e-4*1e-3/Is)
a2.plot([v0,v1,v1],[1e-4,1e-4,1e-3],color=H,lw=2.2)
a2.text(v1+0.008,3e-4,"×10",color=H,fontsize=13,weight="bold",va="center")
a2.text((v0+v1)/2+0.012,2.3e-5,"60 mV",color=H,fontsize=13,weight="bold",ha="center")
a2.text(0.32,10,"garis lurus: arus naik 10×\nsetiap ±60 mV (n = 1)",fontsize=12.5)
fig.subplots_adjust(wspace=0.3); save(fig,"f_iv_linlog.png")
# ---------- temperature
fig,ax=plt.subplots(figsize=(7,4.8))
for T,c in [(25,E),(75,"#C97B2A"),(125,H)]:
    vv=np.linspace(0,0.85,400); vs=vv+0.002*(T-25); ii=Is*(np.exp(vs/VT)-1)*1e3
    ax.plot(vv,ii,color=c,lw=3,label=f"{T} °C")
ax.set_xlim(0.3,0.85); ax.set_ylim(0,10); ax.set_xlabel("$v_D$ (V)"); ax.set_ylabel("$i_D$ (mA)"); clean(ax); ax.legend(frameon=False,loc="upper left")
ax.annotate("",xy=(0.7-0.2,5),xytext=(0.7+np.log(5)*VT-0.0,5),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.8))
ax.text(0.49,5.0,"≈ −2 mV/°C\n(200 mV per 100 °C)",fontsize=12.5,ha="right",va="center")
save(fig,"f_iv_temp.png")
