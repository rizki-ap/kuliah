from common import *
import numpy as np
# title art (dark)
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41")
ax=fig.add_axes([0,0,1,1]); ax.set_facecolor("#1B2A41"); ax.set_xlim(0,10); ax.set_ylim(0,14); ax.axis("off")
VT=0.0259; Is=1e-3/np.exp(0.7/VT)
v=np.linspace(0,0.79,400); i=Is*np.exp(v/VT)*1e3
x=1+v/0.8*8; y=3+np.clip(i,0,9.5)
for lw,a in [(14,0.08),(8,0.15),(3.5,1)]: ax.plot(x[i<9.5],y[i<9.5],color="#7FB3E6",lw=lw,alpha=a,solid_capstyle="round")
ax.plot([1,1],[2.6,13],color="#4A6383",lw=1.5); ax.plot([0.6,9.5],[3,3],color="#4A6383",lw=1.5)
ax.text(9.4,2.4,"$v_D$",color="#CADCFC",fontsize=16,ha="right"); ax.text(1.25,12.6,"$i_D$",color="#CADCFC",fontsize=16)
# diode symbol
cx,cy=4.2,8.6
ax.add_patch(plt.Polygon([(cx-0.8,cy+0.75),(cx-0.8,cy-0.75),(cx+0.55,cy)],fc="#F2C230",ec="#F2C230"))
ax.plot([cx+0.6,cx+0.6],[cy-0.8,cy+0.8],color="#F2C230",lw=5); ax.plot([cx-2.2,cx-0.8],[cy,cy],color="#F2C230",lw=4); ax.plot([cx+0.6,cx+2.0],[cy,cy],color="#F2C230",lw=4)
ax.text(cx-2.2,cy+0.45,"A",color="#F2C230",fontsize=16,weight="bold"); ax.text(cx+1.7,cy+0.45,"K",color="#F2C230",fontsize=16,weight="bold")
fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
# symbol + structure + package
fig,ax=plt.subplots(figsize=(6.4,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,7.1); ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(Rectangle((1.6,4.6),3.4,1.6,fc=PFILL,ec=INK,lw=2)); ax.add_patch(Rectangle((5,4.6),3.4,1.6,fc=NFILL,ec=INK,lw=2))
ax.text(3.3,5.4,"p",fontsize=20,weight="bold",color=H,ha="center",va="center"); ax.text(6.7,5.4,"n",fontsize=20,weight="bold",color=E,ha="center",va="center")
ax.plot([0.6,1.6],[5.4,5.4],color=INK,lw=2.5); ax.plot([8.4,9.4],[5.4,5.4],color=INK,lw=2.5)
ax.text(0.3,6.5,"anoda (A)",fontsize=12.5); ax.text(9.7,6.5,"katoda (K)",fontsize=12.5,ha="right")
cy=3.2
ax.add_patch(plt.Polygon([(4.3,cy+0.6),(4.3,cy-0.6),(5.4,cy)],fc=INK,ec=INK)); ax.plot([5.45,5.45],[cy-0.65,cy+0.65],color=INK,lw=4)
ax.plot([1.6,4.3],[cy,cy],color=INK,lw=2.5); ax.plot([5.45,8.4],[cy,cy],color=INK,lw=2.5)
ax.text(1.6,cy+0.3,"A",fontsize=14,weight="bold"); ax.text(8.2,cy+0.3,"K",fontsize=14,weight="bold")
arrow(ax,2.4,cy-0.45,3.9,cy-0.45,G,lw=2.4); ax.text(2.4,cy-0.95,"arus maju",fontsize=12,color=G)
ax.add_patch(Rectangle((3.6,0.55),2.8,0.9,fc="#2B2B2B",ec=INK,lw=1.5)); ax.add_patch(Rectangle((5.9,0.55),0.3,0.9,fc="#D0D0D0",ec="none"))
ax.plot([1.6,3.6],[1.0,1.0],color="#8A8A8A",lw=3); ax.plot([6.4,8.4],[1.0,1.0],color="#8A8A8A",lw=3)
ax.text(6.05,0.15,"cincin = katoda",fontsize=12,ha="center")
for yy,t in [(5.4,"struktur"),(cy,"simbol"),(1.0,"kemasan")]: ax.text(-0.1,yy,"",fontsize=11)
save(fig,"f_symbol.png")
