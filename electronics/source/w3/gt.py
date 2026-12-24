from common import *
import numpy as np
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41")
ax=fig.add_axes([0,0,1,1]); ax.set_facecolor("#1B2A41"); ax.set_xlim(0,10); ax.set_ylim(0,14); ax.axis("off")
t=np.linspace(0,3,900); vs=np.sin(2*np.pi*t)
x=0.8+t/3*8.6
for lw,a in [(10,0.08),(3,1)]: ax.plot(x,10.2+1.6*vs,color="#6B86A8",lw=lw*0.6,alpha=a)
r=np.abs(vs); v=np.zeros_like(r); vv=0
for k in range(len(t)):
    vv=max(r[k],vv*np.exp(-(t[1]-t[0])/1.6)); v[k]=vv
for lw,a in [(14,0.08),(8,0.15),(3.5,1)]: ax.plot(x,5.2+2.4*np.abs(vs),color="#4A6383",lw=lw*0.5,alpha=a*0.8)
for lw,a in [(14,0.08),(8,0.15),(3.5,1)]: ax.plot(x,5.2+2.4*v,color="#7FB3E6",lw=lw,alpha=a,solid_capstyle="round")
ax.plot([0.6,9.6],[5.2,5.2],color="#4A6383",lw=1.2)
ax.annotate("",xy=(5,8.0),xytext=(5,8.9),arrowprops=dict(arrowstyle="-|>",color="#F2C230",lw=3))
ax.text(9.4,12.3,"AC",color="#CADCFC",fontsize=16,ha="right"); ax.text(9.4,3.9,"DC",color="#CADCFC",fontsize=16,ha="right")
fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
