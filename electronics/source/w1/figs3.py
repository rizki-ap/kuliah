import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#1B2A41"; E="#1F6FB2"; CU="#B87333"; MUTED="#6B7B8C"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK,"axes.edgecolor":INK,"axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK})
T=np.linspace(250,400,200); k=8.62e-5
si=(T/300)**1.5*np.exp(-1.12/(2*k)*(1/T-1/300))*(T/300)**-2.4   # n_i(T) x mobility(T)
cu=300/T                                                       # metal: rho ~ T
fig,ax=plt.subplots(figsize=(6.4,4.6))
ax.semilogy(T-273.15,si,color=E,lw=3.5,label="Silikon murni")
ax.semilogy(T-273.15,cu,color=CU,lw=3.5,label="Tembaga")
ax.axvline(27,color=MUTED,lw=1,ls=":")
ax.text(T[-1]-273.15,si[-1]*0.55,"σ naik:\nn bertambah",ha="right",color=E,fontsize=12,weight="bold")
ax.text(T[-1]-273.15,cu[-1]*0.45,"σ turun:\nμ berkurang",ha="right",color=CU,fontsize=12,weight="bold",va="top")
ax.set_xlabel("Suhu (°C)"); ax.set_ylabel("σ relatif terhadap 27 °C")
ax.legend(frameon=False,loc="upper left"); ax.grid(True,which="both",alpha=0.2)
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.savefig("img/f_sigma_T.png",dpi=200,bbox_inches="tight",facecolor="white")
print(si[0],si[-1])
