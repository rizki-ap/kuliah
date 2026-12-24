from common import *
def block(ax,x0,x1,y0,y1,fc): ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=fc,ec=INK,lw=2.2))
rows=[0.55,1.45,2.35]; cp=[0.35,1.3,2.25,3.2,4.15]; cn=[5.55,6.5,7.45,8.4,9.35]
fig,axs=plt.subplots(3,1,figsize=(10,10.2))
titles=["1. Sebelum bersentuhan: masing-masing netral","2. Bersentuhan: mayoritas berdifusi menyeberang","3. Setimbang: daerah deplesi berisi ion tetap"]
for k,ax in enumerate(axs):
    ax.set_xlim(-0.3,10.3); ax.set_ylim(-1.0,3.95); ax.axis("off"); ax.set_aspect("equal")
    ax.text(5,3.6,titles[k],ha="center",fontsize=16,weight="bold")
    if k==0: block(ax,0,4.85,0.15,3.15,PFILL); block(ax,5.15,10,0.15,3.15,NFILL)
    else: block(ax,0,5,0.15,3.15,PFILL); block(ax,5,10,0.15,3.15,NFILL)
    if k==2:
        ax.add_patch(Rectangle((3.85,0.15),2.2,3.0,fc="white",ec="none",zorder=1))
        for xx in (3.85,6.05): ax.plot([xx,xx],[0.15,3.15],ls="--",color=INK,lw=1.6)
    for y in rows:
        for x in cp:
            ion(ax,x,y,"−",INK)
            if not (k==2 and x>4.0): hole(ax,x+0.36,y+0.33)
        for x in cn:
            ion(ax,x,y,"+",INK)
            if not (k==2 and x<6.0): elec(ax,x+0.36,y+0.33)
    if k==0:
        ax.text(2.42,-0.4,"tipe-p",ha="center",fontsize=15,color=H,weight="bold")
        ax.text(7.58,-0.4,"tipe-n",ha="center",fontsize=15,color=E,weight="bold")
    if k==1:
        arrow(ax,3.6,-0.25,6.4,-0.25,H,lw=3); ax.text(6.55,-0.25,"hole berdifusi ke n",va="center",fontsize=13,color=H,weight="bold")
        arrow(ax,6.4,-0.72,3.6,-0.72,E,lw=3); ax.text(3.45,-0.72,"elektron berdifusi ke p",ha="right",va="center",fontsize=13,color=E,weight="bold")
    if k==2:
        ax.plot([3.85,3.85,6.05,6.05],[-0.1,-0.22,-0.22,-0.1],color=INK,lw=1.6)
        ax.text(3.7,-0.3,"daerah deplesi\n(tanpa pembawa bebas)",ha="right",va="center",fontsize=13,weight="bold")
        arrow(ax,5.9,-0.62,4.1,-0.62,G,lw=3)
        ax.text(6.1,-0.62,"medan listrik E: dari ion (+) ke ion (−)",va="center",fontsize=13,color=G,weight="bold")
fig.subplots_adjust(hspace=0.02)
save(fig,"f_junction_steps.png")
# legend strip
fig,ax=plt.subplots(figsize=(13,0.6)); ax.set_xlim(0,13); ax.set_ylim(0,0.6); ax.axis("off"); ax.set_aspect("equal")
hole(ax,0.3,0.3); ax.text(0.6,0.3,"hole (bergerak)",va="center",fontsize=15)
elec(ax,3.2,0.3); ax.text(3.5,0.3,"elektron (bergerak)",va="center",fontsize=15)
ion(ax,6.6,0.3,"−",INK); ax.text(6.9,0.3,"ion akseptor (tetap)",va="center",fontsize=15)
ion(ax,10.4,0.3,"+",INK); ax.text(10.7,0.3,"ion donor (tetap)",va="center",fontsize=15)
save(fig,"f_legend.png")
