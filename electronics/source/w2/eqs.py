import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"mathtext.fontset":"cm","text.color":"#1B2A41"})
eqs={
"eq_shockley":r"$i_D = I_S\left(e^{\,v_D/nV_T}-1\right)$",
"eq_fwd":r"$i_D \approx I_S\,e^{\,v_D/nV_T}\quad (v_D \gg V_T)$",
"eq_v0":r"$V_0 = V_T\,\ln\!\left(\dfrac{N_A N_D}{n_i^2}\right)$",
"eq_w":r"$W = \sqrt{\dfrac{2\varepsilon_s}{q}\left(\dfrac{1}{N_A}+\dfrac{1}{N_D}\right)\left(V_0+V_R\right)}$",
"eq_x":r"$\dfrac{x_n}{x_p}=\dfrac{N_A}{N_D}$",
"eq_iter":r"$V_2 - V_1 = 2{,}3\,nV_T\,\log_{10}\!\dfrac{I_2}{I_1}$",
"eq_rd":r"$r_d = \dfrac{nV_T}{I_D}$",
"eq_vd":r"$v_D = nV_T\,\ln\!\dfrac{i_D}{I_S}$",
}
for n,t in eqs.items():
    fig=plt.figure(figsize=(0.1,0.1)); fig.text(0,0,t,fontsize=30)
    fig.savefig(f"img/{n}.png",dpi=200,bbox_inches="tight",pad_inches=0.06,transparent=True); plt.close(fig)
print("ok")
