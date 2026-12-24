import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#1B2A41"; MUTED="#6B7B8C"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":14,"text.color":INK,"axes.edgecolor":INK,"xtick.color":INK,"ytick.color":INK})
el=["C (intan)","Si","Ge","Sn (abu-abu)"]; eg=[5.47,1.12,0.66,0.08]
cls=["isolator","semikonduktor","semikonduktor","hampir konduktor"]
col=["#5B6B7F","#1F6FB2","#1F6FB2","#B87333"]
fig,ax=plt.subplots(figsize=(8.2,2.6))
y=range(len(el))[::-1]
ax.barh(list(y),eg,color=col,height=0.62)
for yi,e,c in zip(y,eg,cls):
    ax.text(e+0.12,yi,f"{e:.2f} eV  ·  {c}".replace(".",","),va="center",fontsize=13)
ax.set_yticks(list(y)); ax.set_yticklabels(el,fontsize=14)
ax.set_xlim(0,9.3); ax.set_xlabel("Celah energi $E_g$ pada 300 K (eV)",fontsize=13)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.annotate("",xy=(8.9,-0.3),xytext=(8.9,3.3),arrowprops=dict(arrowstyle="-|>",color="#2E8B57",lw=2.2))
ax.text(8.75,1.5,"ke bawah:\nσ naik",ha="right",va="center",color="#2E8B57",fontsize=13,weight="bold")
fig.savefig("img/f_group4.png",dpi=200,bbox_inches="tight",facecolor="white")
