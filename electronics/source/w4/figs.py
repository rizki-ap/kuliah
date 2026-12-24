import sys; sys.path[:0]=['..','../sim']
from common import *
import numpy as np, colorsys
PU="#7A3E9D"; OR="#C97B2A"
def cl(ax,l=True):
    for s in ["top","right"]+([] if l else ["left"]): ax.spines[s].set_visible(False)
bb=dict(fc="white",ec="none",pad=1.5)
# --- zener IV
fig,ax=plt.subplots(figsize=(6.6,4.9)); ax.axis("off"); ax.set_xlim(-7.4,3.2); ax.set_ylim(-6.4,3.6)
for a,b in (((-7.3,0),(3.1,0)),((0,-6.3),(0,3.5))): ax.annotate("",xy=b,xytext=a,arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.5))
v=np.linspace(0,.8,300); ax.plot(v/.8*2.2,np.clip(3.2*np.exp((v-.8)/.05),0,3.2),color=E,lw=3)
i=np.linspace(0.25,5.9,200); vz=-5.0-0.10*(i-0.25)-0.0*i; x=np.linspace(-4.75,0,200)
ax.plot(x,-0.08-0.0*x,color=H,lw=3); ax.plot(np.r_[-4.75,-4.93,vz],np.r_[-0.08,-0.14,-i],color=PU,lw=3.4)
for yy,l,t in ((0.45,"$I_{ZK}$","lutut (minimum)"),(2.4,"$I_{ZT}$","arus uji di datasheet"),(5.4,"$I_{ZM}$","maksimum (batas daya)")):
    xx=-5.0-0.10*(yy-0.25); ax.plot([xx],[-yy],"o",ms=9,color=PU); ax.plot([xx,0],[-yy,-yy],ls=":",color=MU,lw=1.2); ax.text(-2.55 if yy>1 else -2.3,-yy-0.18,l+"  "+t,ha="center",va="top",fontsize=11.5)
ax.text(-5.3,0.3,"$-V_Z$",fontsize=15,ha="center",color=PU,weight="bold"); ax.text(1.75,-0.55,"0,7 V",fontsize=12,ha="center")
ax.text(2.75,-0.55,"$v$",fontsize=14); ax.text(0.15,3.2,"$i$",fontsize=14)
ax.text(-7.3,-3.9,"kemiringan\n$1/r_z$",fontsize=12,color=PU); ax.text(0.5,2.2,"maju:\nseperti\ndioda biasa",fontsize=12,color=E,ha="left") if False else ax.text(-0.25,2.5,"maju: seperti dioda biasa",fontsize=12.5,color=E,ha="right")
ax.text(-2.75,0.95,"mundur, belum breakdown: off",fontsize=11.5,color=H,ha="center")
save(fig,"f_zener_iv.png")
# --- VO vs RL
fig,ax=plt.subplots(figsize=(6.4,4.4)); RL=np.linspace(0,800,900); vo=np.minimum(20*RL/(RL+220),10)
ax.plot(RL,20*RL/(RL+220),color=MU,lw=1.8,ls="--",label="tanpa Zener"); ax.plot(RL,vo,color=E,lw=3.2,label="dengan Zener 10 V")
ax.axvspan(0,220,color="#FBE3D6",alpha=.55,lw=0); ax.axvline(220,color=H,lw=1.4,ls=":")
ax.text(110,13.2,"Zener off:\ntidak ada\nregulasi",ha="center",fontsize=11.5,color=H); ax.text(520,8.2,"Zener on: $V_O$ = $V_Z$",ha="center",fontsize=13,color=E,weight="bold")
for r,y in ((180,9),(280,10)): ax.plot(r,y,"o",ms=9,color=INK,zorder=5)
ax.annotate("180 Ω → 9 V",xy=(180,9),xytext=(270,6.9),fontsize=12,arrowprops=dict(arrowstyle="->",color=INK)); ax.annotate("280 Ω → 10 V",xy=(280,10),xytext=(330,11.2),fontsize=12) if False else ax.text(292,10.35,"280 Ω → 10 V",fontsize=12)
ax.text(226,0.5,"$R_{L,min}$ = 220 Ω",fontsize=12,color=H); ax.set_xlim(0,800); ax.set_ylim(0,17); ax.set_xlabel("$R_L$ (Ω)"); ax.set_ylabel("$V_O$ (V)"); cl(ax); ax.legend(frameon=False,loc="center right",fontsize=12,bbox_to_anchor=(1,.3))
save(fig,"f_zreg.png")
# --- corners
fig,ax=plt.subplots(figsize=(6.4,3.9)); lab=["9 V\nbeban 20 mA","9 V\ntanpa beban","12 V\nbeban 20 mA","12 V\ntanpa beban"]; IS=[26,26,46,46]; IL=[20,0,20,0]
IZ=[a-b for a,b in zip(IS,IL)]; ax.bar(range(4),IZ,color=PU,width=.6,label="$I_Z$"); ax.bar(range(4),IL,bottom=IZ,color="#9CC3A8",width=.6,label="$I_L$")
for k in range(4): ax.text(k,IZ[k]/2,f"{IZ[k]} mA",ha="center",va="center",color="white",fontsize=13,weight="bold")
ax.axhline(5,color=H,lw=1.6,ls="--"); ax.text(3.75,6.2,"minimum 5 mA",color=H,fontsize=11.5,ha="right",bbox=dict(fc="white",ec="none",pad=1,alpha=.85)) if False else ax.text(-0.45,2.0,"",fontsize=1)
ax.annotate("terkritis:\nZener hampir mati",xy=(0,27),xytext=(-.05,36),ha="center",fontsize=12,color=H,arrowprops=dict(arrowstyle="->",color=H)); ax.annotate("terpanas:\n$P_Z$ = 235 mW",xy=(3,47),xytext=(3,53),ha="center",fontsize=12,color=H)
ax.set_xticks(range(4)); ax.set_xticklabels(lab,fontsize=11); ax.set_ylabel("arus (mA)"); ax.set_ylim(0,62); ax.set_xlim(-.85,3.5); cl(ax); ax.legend(frameon=False,loc="upper center",ncol=2,fontsize=13)
save(fig,"f_zcorner.png")
# --- zener clipper wave
fig,ax=plt.subplots(figsize=(6.6,3.9)); t=np.linspace(0,2,1200); vi=10*np.sin(2*np.pi*t); vo=np.clip(vi,-7,7)
ax.plot(t,vi,color=MU,lw=1.8,ls="--",label="$v_I$"); ax.plot(t,vo,color=E,lw=3.2,label="$v_O$"); ax.axhline(0,color=INK,lw=1)
for y in (7,-7): ax.axhline(y,color=PU,lw=1,ls=":")
ax.set_yticks([-10,-7,0,7,10]); ax.set_yticklabels(["−10","−7,0","0","+7,0","10"]); ax.set_xticks([]); ax.set_ylim(-11.5,14.5); ax.set_xlim(0,2); cl(ax); ax.legend(frameon=False,loc="upper right",ncol=2)
ax.text(0.02,11.6,"$V_Z$ + 0,7 = 6,3 + 0,7 = 7,0 V",fontsize=12.5,color=PU,weight="bold"); save(fig,"f_zclip.png")
# --- TVS surge
fig,ax=plt.subplots(figsize=(6.2,3.9)); t=np.linspace(0,100,1500); s=5+60*np.exp(-((t-22)/4)**2)*(t<22)+60*np.exp(-(t-22)/16)*(t>=22); c=np.minimum(s,9.2+0.02*np.maximum(s-9.2,0))
ax.plot(t,s,color=MU,lw=2,ls="--",label="tanpa TVS"); ax.plot(t,c,color=E,lw=3.2,label="dengan TVS"); ax.set_ylim(0,42); ax.set_xlim(0,100)
ax.axhline(9.2,color=H,lw=1,ls=":"); ax.text(99,11,"dijepit ≈ 9 V",ha="right",color=H,fontsize=13,weight="bold"); ax.text(1.5,1.8,"normal 5 V",fontsize=12,color=E); ax.text(33,37,"puncak bisa ratusan\nsampai ribuan volt",fontsize=12,color=MU)
ax.set_xlabel("waktu"); ax.set_xticks([]); ax.set_ylabel("tegangan jalur (V)"); cl(ax); ax.legend(frameon=False,loc="center right",fontsize=12); save(fig,"f_tvs.png")
# --- LED emission
fig,ax=plt.subplots(figsize=(6.0,4.1)); ax.axis("off"); ax.set_xlim(-0.7,9.3); ax.set_ylim(0.4,6.4)
ax.add_patch(Rectangle((0.8,5.0),6.4,1.2,fc="#DCE8F5",ec=E,lw=2)); ax.add_patch(Rectangle((0.8,0.7),6.4,1.2,fc="#C9D6E3",ec=INK,lw=2))
ax.text(1.0,5.85,"pita konduksi",fontsize=12.5,color=E,va="center"); ax.text(1.0,1.0,"pita valensi",fontsize=12.5,va="center")
ax.plot([4.2],[5.3],"o",ms=15,color=E); ax.plot([4.2],[1.6],"o",ms=15,mfc="white",mec=H,mew=2.6); arrow(ax,4.2,5.0,4.2,1.95,G,lw=3)
xw=np.linspace(4.7,8.3,200); ax.plot(xw,3.45+0.28*np.sin((xw-4.7)*8),color="#D9480F",lw=2.6); arrow(ax,8.2,3.45,8.9,3.45,"#D9480F",lw=2.6)
ax.text(6.9,4.15,"foton",fontsize=14,color="#D9480F",weight="bold",ha="center"); ax.text(1.0,3.45,"elektron jatuh\nmengisi hole",fontsize=12.5,color=G,va="center"); ax.annotate("",xy=(0.45,5.0),xytext=(0.45,1.9),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.6)); ax.text(0.25,3.45,"$E_g$",fontsize=15,ha="right",va="center")
save(fig,"f_led_emit.png")
# --- LED IV
def wl(l):
    g=.8
    if l<440:r,gg,b=-(l-440)/60,0,1
    elif l<490:r,gg,b=0,(l-440)/50,1
    elif l<510:r,gg,b=0,1,-(l-510)/20
    elif l<580:r,gg,b=(l-510)/70,1,0
    elif l<645:r,gg,b=1,-(l-645)/65,0
    else:r,gg,b=1,0,0
    f=1 if 420<=l<=700 else (0.3+0.7*(l-380)/40 if l<420 else max(0.0,0.3+0.7*(780-l)/80))
    f=max(f,0); return tuple(max(0,(max(c,0)*f))**g for c in (r,gg,b))
fig,ax=plt.subplots(figsize=(6.4,4.2))
for n,vf,c in (("inframerah 940 nm",1.2,"#5B6B7F"),("merah 630 nm",2.0,"#C62828"),("kuning 590 nm",2.1,"#C98A00"),("hijau 525 nm",3.0,"#2E8B57"),("biru 470 nm",3.1,"#1F4FC2")):
    v=np.linspace(0,4,2000); i=np.zeros_like(v)
    I=np.linspace(1e-6,25,1500); V=vf+0.055*np.log(I/10)+0.010*(I-10); ax.plot(V,I,color=c,lw=3); 
for x,y,n,c in ((1.17,22,"inframerah",  "#5B6B7F"),(1.93,18.5,"merah","#C62828"),(2.33,22,"kuning","#C98A00"),(2.88,18.5,"hijau","#2E8B57"),(3.32,22,"biru","#1F4FC2")): ax.text(x if n!="inframerah" else 1.12,y,n,fontsize=12.5,color=c,weight="bold",ha="right" if n in("inframerah","merah","hijau") else "left")
ax.axhline(10,color=MU,lw=1,ls=":"); ax.text(0.03,10.4,"10 mA",fontsize=11.5,color=MU); ax.set_xlim(0,3.9); ax.set_ylim(0,25); ax.set_xlabel("$V_F$ (V)"); ax.set_ylabel("$I_F$ (mA)"); cl(ax); save(fig,"f_led_iv.png")
# --- spectrum
fig,ax=plt.subplots(figsize=(12,1.35)); L=np.arange(380,1000,1.0); im=np.array([[wl(l) for l in L]]*2); ax.imshow(im,extent=(380,1000,0,1),aspect="auto")
ax.set_yticks([]); ax.set_xlabel("panjang gelombang λ (nm)     →     λ = 1240 / $E$(eV)",fontsize=13)
for l,n,m in ((405,"ungu","3,06"),(470,"biru","2,64"),(525,"hijau","2,36"),(590,"kuning","2,10"),(630,"merah","1,97"),(850,"IR","1,46"),(940,"IR remote","1,32")):
    ax.plot([l,l],[0,1],color="white",lw=1.6); ax.text(l+{"kuning":-5,"merah":11}.get(n,0),1.08,f"{n}\n{m} eV",ha="center",va="bottom",fontsize=12)
ax.axvspan(780,1000,color="#2b2b2b"); ax.text(895,0.5,"tak terlihat mata",color="white",ha="center",va="center",fontsize=11); [ax.plot([l,l],[0,1],color="white",lw=1.2) for l in (850,940)] if False else None
ax.set_xlim(380,1000); save(fig,"f_spectrum.png")
# --- photodiode IV
fig,ax=plt.subplots(figsize=(6.6,4.6)); v=np.linspace(-6,0.52,3000); VT=.0259
for IP,c,n in ((0,INK,"gelap"),(20,OR,"redup"),(40,"#E2A93B","terang"),(60,"#F2C230","sangat terang")):
    i=1e-6*(np.exp(np.minimum(v,.6)/VT)-1)*0.15-IP; xx=np.where(v<0,v,v*4); m=i<25; ax.plot(xx[m],i[m],color=c,lw=3); ax.text(-5.9,-IP+2.2,n,fontsize=12,color=c if c!="#F2C230" else "#B78900",weight="bold")
ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=INK,lw=1); ax.plot([-5,0],[0,-50],color=E,lw=2.2,ls="--"); ax.text(-4.3,-14.5,"",fontsize=1)
for IP in (20,40): 
    vv=-5+IP/50*5; ax.plot(-5+IP*0.1,-IP,"o",ms=9,color=E,zorder=6)
ax.text(-2.3,-33.5,"garis beban $R_L$",color=E,fontsize=12,rotation=-31) if False else ax.text(-0.15,-54,"garis beban $R_L$",color=E,fontsize=12,ha="right")
ax.add_patch(Rectangle((0,-68),2.4,68,fc="#D7EEDF",ec="none",zorder=0)); ax.text(0.95,-30,"kuadran IV:\nsel surya",ha="center",fontsize=11.5,color=G,weight="bold",va="center"); ax.text(-3.2,14,"kuadran III: fotodioda\n(prategangan mundur)",ha="center",fontsize=12,color=E,weight="bold")
ax.set_xlim(-6,2.5); ax.set_ylim(-68,25); ax.set_xticks([-5,0]); ax.set_xticklabels(["−5 V","0"]); ax.set_yticks([0,-20,-40,-60]); ax.set_yticklabels(["0","−20","−40","−60"]); ax.set_ylabel("$i_D$ (µA)"); cl(ax); save(fig,"f_pd_iv.png")
# --- solar
fig,ax=plt.subplots(figsize=(6.2,4.1)); IL,I0=3.0,1e-10; v=np.linspace(0,.6249,2000); i=IL-I0*(np.exp(v/VT)-1); p=v*i; k=p.argmax()
ax.plot(v,i,color=E,lw=3.2); ax2=ax.twinx(); ax2.plot(v,p,color=H,lw=2.4,ls="--"); ax.plot(v[k],i[k],"o",ms=11,color=INK,zorder=6); ax.add_patch(Rectangle((0,0),v[k],i[k],fc="#D7EEDF",ec="none",zorder=0))
ax.text(0.02,3.1,"$I_{SC}$ = 3 A",fontsize=13,color=E); ax.text(0.628,0.12,"$V_{OC}$ = 0,62 V",fontsize=12.5,color=E,ha="left"); ax.annotate("MPP: 0,545 V; 2,86 A\n= 1,56 W",xy=(v[k],i[k]),xytext=(0.12,1.9),fontsize=12.5,arrowprops=dict(arrowstyle="->",color=INK)); ax.text(0.30,0.75,"daya",color=H,fontsize=12.5,rotation=0)
ax.set_xlim(0,.78); ax.set_ylim(0,3.6); ax2.set_ylim(0,3.6); ax2.set_yticks([]); ax.set_xlabel("V (V)"); ax.set_ylabel("I (A)"); cl(ax); [ax2.spines[s].set_visible(False) for s in ("top","right")]; save(fig,"f_solar.png")
# --- cascade level
fig,ax=plt.subplots(figsize=(5.8,3.6)); vals=[5,4.3,3.6,2.9,2.2]; ax.bar(range(5),vals,color=[E,"#4C8CC4","#7BA9D3","#A9C6E2","#CFDFEF"],width=.62)
for k,vv in enumerate(vals): ax.text(k,vv+.12,f"{vv:.1f} V".replace(".",","),ha="center",fontsize=13,weight="bold")
ax.axhline(3.5,color=H,lw=1.6,ls="--"); ax.text(4.42,3.62,"batas '1'\nCMOS 5 V: 3,5 V",ha="right",color=H,fontsize=12); ax.set_xticks(range(5)); ax.set_xticklabels(["masukan","1 gerbang","2","3","4"],fontsize=12); ax.set_ylabel("level '1' (V)"); ax.set_ylim(0,5.8); cl(ax); save(fig,"f_cascade.png")
# --- title
fig=plt.figure(figsize=(5.433,7.5)); fig.patch.set_facecolor("#1B2A41"); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,10); ax.set_ylim(0,13.8); ax.axis("off")
for r,a in ((3.4,.05),(2.7,.08),(2.0,.13),(1.45,.22)): ax.add_patch(Circle((5,8.6),r,fc="#FF6B4A",ec="none",alpha=a))
ax.add_patch(plt.Polygon([(4.0,9.5),(6.0,9.5),(5,7.9)],fc="#FF6B4A",ec="#FFB199",lw=2)); ax.plot([4.0,6.0],[7.8,7.8],color="#FFB199",lw=6); ax.plot([5,5],[9.5,12.3],color="#CADCFC",lw=4); ax.plot([5,5],[7.8,5.0],color="#CADCFC",lw=4)
for dx,dy in ((0,0),(0.1,-0.95)): ax.annotate("",xy=(8.5+dx,9.9+dy),xytext=(6.9+dx,9.0+dy),arrowprops=dict(arrowstyle="-|>",color="#F2C230",lw=4,mutation_scale=26))
yy=np.r_[5.0,4.75,4.45,4.15,3.85,3.55,3.25,3.0]; xx=np.r_[5,5.5,4.5,5.5,4.5,5.5,4.5,5]; ax.plot(xx,yy,color="#CADCFC",lw=4); ax.plot([5,5],[3.0,2.0],color="#CADCFC",lw=4)
for w,y in ((1.3,2.0),(.8,1.65),(.35,1.3)): ax.plot([5-w,5+w],[y,y],color="#CADCFC",lw=4)
fig.savefig("img/f_title.png",dpi=200,facecolor="#1B2A41"); plt.close(fig)
