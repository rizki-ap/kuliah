from common import *
def battery(ax,xc,y,plus_left,label):
    # horizontal battery: two plates at xc-0.12 / xc+0.12 ; long plate = +
    xl,xr=xc-0.14,xc+0.14
    long_x,short_x=(xl,xr) if plus_left else (xr,xl)
    ax.plot([long_x,long_x],[y-0.42,y+0.42],color=INK,lw=3); ax.plot([short_x,short_x],[y-0.22,y+0.22],color=INK,lw=5)
    ax.text(long_x+(-0.3 if plus_left else 0.3),y+0.45,"+",ha="center",fontsize=17,weight="bold")
    ax.text(short_x+(0.3 if plus_left else -0.3),y+0.45,"−",ha="center",fontsize=17,weight="bold")
    ax.text(xc,y+1.15,label,ha="center",va="center",fontsize=16,weight="bold")
    return xl,xr
def junction(ax,W,fwd,title,col,note):
    ax.set_xlim(-0.6,10.6); ax.set_ylim(-2.9,4.3); ax.axis("off"); ax.set_aspect("equal")
    c=5.0; ax.add_patch(Rectangle((0.6,1.2),c-W/2-0.6,2.2,fc=PFILL,ec=INK,lw=2.2)); ax.add_patch(Rectangle((c+W/2,1.2),9.4-c-W/2,2.2,fc=NFILL,ec=INK,lw=2.2))
    ax.add_patch(Rectangle((c-W/2,1.2),W,2.2,fc="white",ec=INK,lw=2.2,ls="--"))
    ax.add_patch(Rectangle((0.3,1.2),0.3,2.2,fc="#9AA5B1",ec=INK,lw=1.5)); ax.add_patch(Rectangle((9.4,1.2),0.3,2.2,fc="#9AA5B1",ec=INK,lw=1.5))
    ax.text(2.3,3.65,"p",fontsize=17,color=H,weight="bold",ha="center"); ax.text(7.7,3.65,"n",fontsize=17,color=E,weight="bold",ha="center")
    ax.text(c,3.65,"W",fontsize=15,ha="center")
    for y in (1.65,2.3,2.95):
        for x in np_range(0.95,c-W/2-0.2): hole(ax,x,y,0.15)
        for x in np_range(c+W/2+0.3,9.15): elec(ax,x,y,0.15)
        n=max(1,int((W/2)/0.5))
        for i in range(n):
            xx=c-W/2+(i+0.5)*W/(2*n); ion(ax,xx,y,"−",INK,0.28)
            ion(ax,c+(i+0.5)*W/(2*n),y,"+",INK,0.28)
    # wires
    ax.plot([0.45,0.45,4.55],[1.2,-1.0,-1.0],color=INK,lw=2.2); ax.plot([9.55,9.55,5.45],[1.2,-1.0,-1.0],color=INK,lw=2.2)
    battery(ax,5.0,-1.0,fwd,"$V_F$" if fwd else "$V_R$")
    ax.text(5,4.05+0.0,title,ha="center",fontsize=16,weight="bold",color=col) if False else None
    if fwd:
        arrow(ax,2.0,-1.75,8.0,-1.75,G,lw=3.2); ax.text(5,-2.35,note,ha="center",fontsize=14,color=G,weight="bold")
    else:
        arrow(ax,8.0,-1.75,2.0,-1.75,H,lw=1.4,ls="--"); ax.text(5,-2.35,note,ha="center",fontsize=14,color=H,weight="bold")
def np_range(a,b,step=0.55):
    out=[];x=a
    while x<=b: out.append(x); x+=step
    return out
fig,ax=plt.subplots(figsize=(7,4.8)); junction(ax,0.9,True,"","", "arus besar (difusi mayoritas)"); save(fig,"f_bias_fwd.png")
fig,ax=plt.subplots(figsize=(7,4.8)); junction(ax,3.0,False,"","", "arus sangat kecil ≈ −I$_S$ (drift minoritas)"); save(fig,"f_bias_rev.png")
