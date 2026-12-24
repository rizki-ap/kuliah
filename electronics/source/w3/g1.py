from common import *
import numpy as np
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(15,4.6)); ax.set_xlim(0,15); ax.set_ylim(0,4.6); ax.axis("off")
blocks=[("Jala-jala PLN","220–230 V, 50 Hz","#5B6B7F"),("Trafo","turunkan tegangan","#5B6B7F"),("Penyearah","AC → satu arah",E),("Filter C","ratakan",E),("Regulator","tegangan tetap","#8A6FB0"),("Beban","mis. 5 V, 0,5 A","#5B6B7F")]
t=np.linspace(0,2,400); w=2*np.pi*1*t
wav=[np.sin(w)*1.0, np.sin(w)*0.45, np.abs(np.sin(w))*0.45, None, np.full_like(t,0.3), np.full_like(t,0.3)]
# ripple wave
r=np.abs(np.sin(w))*0.45; rr=np.zeros_like(t); v=0
for k in range(len(t)):
    v=max(r[k], v*np.exp(-(t[1]-t[0])/1.2)); rr[k]=v
wav[3]=rr
for k,(a,b,c) in enumerate(blocks):
    x=0.15+k*2.5
    ax.add_patch(FancyBboxPatch((x,2.6),2.0,1.3,boxstyle="round,pad=0.02,rounding_size=0.12",fc=c,ec=c))
    ax.text(x+1.0,3.42,a,ha="center",va="center",color="white",fontsize=14,weight="bold")
    ax.text(x+1.0,2.98,b,ha="center",va="center",color="white",fontsize=11.5)
    if k<5: arrow(ax,x+2.03,3.25,x+2.47,3.25,INK,lw=2.2)
    xx=x+0.1+t/2*1.8; base=1.25
    ax.plot([x+0.1,x+1.9],[base,base],color=MU,lw=0.8)
    ax.plot(xx,base+wav[k]*0.95,color=c if k not in (0,1,5) else INK,lw=2.4)
ax.plot([2.65+2.5,2.65+2.5+4.45],[4.25,4.25],color=E,lw=3)
ax.text(2.65+2.5+2.22,4.42,"minggu 3",ha="center",fontsize=14,color=E,weight="bold")
ax.plot([10.15,12.15],[4.25,4.25],color="#8A6FB0",lw=3)
ax.text(11.15,4.42,"minggu 4 (Zener) dan Elektronika 2",ha="center",fontsize=12,color="#8A6FB0",weight="bold")
ax.text(7.5,0.25,"Bentuk tegangan di setiap tahap",ha="center",fontsize=13,color=MU,style="italic")
save(fig,"f_supply.png")
