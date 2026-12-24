import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"mathtext.fontset":"cm","text.color":"#1B2A41"})
eqs={
"eq_vr":r"$V_r \approx \dfrac{V_p}{2fRC} = \dfrac{I_L}{2fC}$",
"eq_vr_h":r"$V_r \approx \dfrac{V_p}{fRC}\quad$(setengah gelombang)",
"eq_vdc":r"$V_{DC} \approx V_p - \dfrac{V_r}{2}$",
"eq_theta":r"$\omega\Delta t \approx \sqrt{2V_r/V_p}$",
"eq_idmax":r"$i_{D,\max} \approx I_L\left(1+\pi\sqrt{2V_p/V_r}\right)$",
"eq_cmin":r"$C \geq \dfrac{I_L}{2f\,V_r}$",
"eq_avg_h":r"$V_{avg} = V_p/\pi$",
"eq_avg_f":r"$V_{avg} = 2V_p/\pi$",
}
for n,t in eqs.items():
    fig=plt.figure(figsize=(0.1,0.1)); fig.text(0,0,t,fontsize=30)
    fig.savefig(f"img/{n}.png",dpi=200,bbox_inches="tight",pad_inches=0.06,transparent=True); plt.close(fig)
print("ok")
