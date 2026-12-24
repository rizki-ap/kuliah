import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, FancyBboxPatch

OUT = "img/"
INK = "#1B2A41"; E = "#1F6FB2"; H = "#D9480F"; DON = "#F2C230"; ACC = "#3BB273"
BAND = "#C9D6E3"; GAP = "#FFFFFF"; MUTED = "#6B7B8C"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "axes.edgecolor": INK,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "text.color": INK})

def save(fig, name):
    fig.savefig(OUT + name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)

def arrow(ax, x0, y0, x1, y1, c=INK, lw=2, ms=18, style="-|>"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms, color=c, lw=lw))

# 1. resistivity scale -------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 3.6))
items = [("Tembaga", 1.7e-8, 1.7e-8, "#B87333"), ("Si terdoping", 1e-5, 1e-1, E),
         ("Ge murni", 0.46, 0.46, "#7A8FA6"), ("Si murni (300 K)", 2.3e3, 2.3e3, "#4A6FA5"),
         ("Kaca", 1e10, 1e14, "#5A9E8F"), ("Kuarsa", 1e16, 1e17, "#8E6C8A")]
ax.axvspan(1e-9, 1e-5, color="#F4E4D4"); ax.axvspan(1e-5, 1e7, color="#DCE8F5"); ax.axvspan(1e7, 1e18, color="#E3F0E8")
for x, t in [(3e-8, "KONDUKTOR"), (3e0, "SEMIKONDUKTOR"), (1e13, "ISOLATOR")]:
    ax.text(x, 6.6, t, ha="center", fontsize=13, weight="bold", color=INK)
for i, (n, a, b, c) in enumerate(items):
    y = 5.4 - i * 0.95
    if a == b:
        ax.plot(a, y, "o", ms=13, color=c)
    else:
        ax.plot([a, b], [y, y], lw=11, color=c, solid_capstyle="round")
    ax.text(b * 3, y, n, va="center", fontsize=12)
ax.set_xscale("log"); ax.set_xlim(1e-9, 1e18); ax.set_ylim(0, 7.2); ax.set_yticks([])
ax.set_xlabel("Resistivitas ρ (Ω·m), skala logaritmik")
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
save(fig, "f_resistivity.png")

# 2. R = rho l / A bar ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 3.2)); ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
front = [(2, 1), (7, 1), (7, 3), (2, 3)]
ax.add_patch(plt.Polygon(front, color="#9DB7D5", ec=INK, lw=2))
ax.add_patch(plt.Polygon([(2, 3), (7, 3), (8, 3.8), (3, 3.8)], color="#C3D4E8", ec=INK, lw=2))
ax.add_patch(plt.Polygon([(7, 1), (8, 1.8), (8, 3.8), (7, 3)], color="#7C9CC2", ec=INK, lw=2))
arrow(ax, 2, 0.5, 7, 0.5, style="<|-|>"); ax.text(4.5, 0.05, "panjang  l", ha="center", fontsize=14)
ax.text(7.55, 2.4, "A", fontsize=18, weight="bold", ha="center")
ax.plot([0.6, 2], [2, 2], color=INK, lw=2); ax.plot([7, 9.4], [2, 2], color=INK, lw=2)
ax.add_patch(Circle((0.6, 2), 0.12, color=INK)); ax.add_patch(Circle((9.4, 2), 0.12, color=INK))
ax.text(4.5, 4.4, r"$R=\rho\,\dfrac{l}{A}$      $\sigma=\dfrac{1}{\rho}$", ha="center", fontsize=18)
save(fig, "f_rlA.png")

# 3. levels -> bands -----------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.2)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
ax.text(1.5, 5.6, "1 atom Si", ha="center", fontsize=13, weight="bold")
ax.plot([0.7, 2.3], [3.8, 3.8], color=E, lw=3); ax.plot([0.7, 2.3], [2.0, 2.0], color=INK, lw=3)
ax.text(1.5, 4.05, "level kosong", ha="center", fontsize=10, color=MUTED); ax.text(1.5, 1.6, "level valensi", ha="center", fontsize=10, color=MUTED)
ax.text(5, 5.6, "beberapa atom", ha="center", fontsize=13, weight="bold")
for d in np.linspace(-0.25, 0.25, 5):
    ax.plot([4.2, 5.8], [3.8 + d, 3.8 + d], color=E, lw=1.5); ax.plot([4.2, 5.8], [2.0 + d, 2.0 + d], color=INK, lw=1.5)
ax.text(9.5, 5.6, "kristal (~$10^{22}$ atom/cm³)", ha="center", fontsize=13, weight="bold")
ax.add_patch(Rectangle((8.3, 3.5), 2.4, 1.3, color="#DCE8F5", ec=E, lw=2)); ax.text(9.5, 4.15, "pita konduksi", ha="center", fontsize=12)
ax.add_patch(Rectangle((8.3, 0.6), 2.4, 1.9, color=BAND, ec=INK, lw=2)); ax.text(9.5, 1.55, "pita valensi", ha="center", fontsize=12)
arrow(ax, 11.1, 2.55, 11.1, 3.45, style="<|-|>"); ax.text(11.3, 2.95, "$E_g$", fontsize=15)
arrow(ax, 2.6, 2.9, 4.0, 2.9); arrow(ax, 6.1, 2.9, 8.0, 2.9)
ax.text(6, 0.2, "Level energi yang sama dari banyak atom bergabung menjadi pita", ha="center", fontsize=11, color=MUTED)
save(fig, "f_levels_to_bands.png")

# 4. three band diagrams ----------------------------------------------------------
fig, axs = plt.subplots(1, 3, figsize=(12, 5.4))
specs = [("Konduktor", None), ("Semikonduktor", 1.12), ("Isolator", 9.0)]
X0, BW = 0.4, 3.6; XC = X0 + BW / 2
for ax, (t, eg) in zip(axs, specs):
    ax.set_xlim(0, 6); ax.set_ylim(0, 10); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=16, weight="bold")
    if eg is None:
        ax.add_patch(Rectangle((X0, 1), BW, 4.6, color=BAND, ec=INK, lw=2))
        ax.add_patch(Rectangle((X0, 4.4), BW, 4.6, color="#DCE8F5", ec=E, lw=2, alpha=0.85))
        ax.text(XC, 2.5, "pita valensi", ha="center"); ax.text(XC, 7.5, "pita konduksi", ha="center")
        ax.text(XC, 5.05, "tumpang tindih", ha="center", fontsize=11, weight="bold", color=H)
        for x in np.linspace(X0 + 0.3, X0 + BW - 0.3, 9): ax.add_patch(Circle((x, 4.65), 0.09, color=E))
    else:
        top0 = 4.0 if eg < 2 else 2.4; top1 = top0 + (1.4 if eg < 2 else 5.2)
        ax.add_patch(Rectangle((X0, 1), BW, top0 - 1, color=BAND, ec=INK, lw=2))
        ax.add_patch(Rectangle((X0, top1), BW, 9.2 - top1, color="#DCE8F5", ec=E, lw=2))
        ax.text(XC, (1 + top0) / 2, "pita valensi", ha="center"); ax.text(XC, (top1 + 9.2) / 2, "pita konduksi", ha="center")
        arrow(ax, X0 + BW + 0.35, top0, X0 + BW + 0.35, top1, style="<|-|>", ms=14)
        ax.text(X0 + BW + 0.5, (top0 + top1) / 2, f"$E_g$\n≈{str(eg).replace('.', ',')} eV", fontsize=12, va="center")
        if eg < 2:
            for x in [X0 + 0.8, XC, X0 + BW - 0.8]: ax.add_patch(Circle((x, top1 + 0.3), 0.11, color=E))
            for x in [X0 + 0.8, XC, X0 + BW - 0.8]: ax.add_patch(Circle((x, top0 - 0.3), 0.11, fc="white", ec=H, lw=2))
        else:
            ax.text(XC, (top0 + top1) / 2, "celah sangat lebar\n(contoh: SiO₂)", ha="center", fontsize=11, color=MUTED)
save(fig, "f_bands3.png")

# 5. band-gap bar chart -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4))
mats = ["Ge", "Si", "GaAs", "SiC (4H)", "GaN", "SiO₂"]; eg = [0.66, 1.12, 1.42, 3.26, 3.4, 9.0]
cols = ["#7A8FA6", E, "#8E6C8A", "#C97B2A", "#C97B2A", "#5A9E8F"]
use = ["detektor IR", "chip (CPU, memori)", "RF, LED inframerah", "daya: inverter EV", "daya & LED biru", "isolator gate MOSFET"]
b = ax.barh(mats, eg, color=cols)
for i, (v, u) in enumerate(zip(eg, use)): ax.text(v + 0.15, i, f"{v:g} eV — {u}", va="center", fontsize=11)
ax.set_xlim(0, 14); ax.set_xlabel("Celah energi $E_g$ pada 300 K (eV)"); ax.invert_yaxis()
for s in ["top", "right"]: ax.spines[s].set_visible(False)
save(fig, "f_bandgaps.png")

# 6. hole movement (3 frames) -----------------------------------------------------
fig, axs = plt.subplots(1, 3, figsize=(12, 2.6))
for k, ax in enumerate(axs):
    ax.set_xlim(0, 6); ax.set_ylim(0, 2.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(f"t{k+1}", fontsize=13, weight="bold")
    for i in range(6):
        filled = (i != (4 - k * 1))
        ax.add_patch(Circle((0.5 + i, 1.2), 0.32, fc=E if filled else "white", ec=H if not filled else E, lw=2.5))
    if k < 2:
        src = 3 - k; dst = 4 - k
        arrow(ax, 0.5 + src, 1.75, 0.5 + dst, 1.75, c=E, ms=14)
    ax.text(3, 0.25, "hole bergerak ke kiri", ha="center", fontsize=10, color=H)
fig.text(0.5, -0.04, "Elektron valensi melompat ke ikatan kosong di sebelahnya → yang tampak bergerak adalah hole (muatan +q)",
         ha="center", fontsize=11, color=MUTED)
save(fig, "f_hole_move.png")

# 7. generation / recombination ------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 4.9)); ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((0.5, 4.3), 9, 2.2, color="#DCE8F5", ec=E, lw=2)); ax.text(9.3, 6.1, "pita konduksi", ha="right")
ax.add_patch(Rectangle((0.5, 0.4), 9, 2.2, color=BAND, ec=INK, lw=2)); ax.text(9.3, 0.7, "pita valensi", ha="right")
ax.add_patch(Circle((2.5, 4.75), 0.22, color=E)); ax.add_patch(Circle((2.5, 2.15), 0.22, fc="white", ec=H, lw=2.5))
arrow(ax, 2.5, 2.45, 2.5, 4.45, c=E, lw=3); ax.text(2.8, 3.35, "GENERASI\n(energi panas/cahaya)", fontsize=10, color=E, weight="bold")
ax.add_patch(Circle((7.0, 4.75), 0.22, color=E)); ax.add_patch(Circle((7.0, 2.15), 0.22, fc="white", ec=H, lw=2.5))
arrow(ax, 7.0, 4.45, 7.0, 2.45, c=H, lw=3); ax.text(7.3, 3.35, "REKOMBINASI\n(energi dilepas)", fontsize=10, color=H, weight="bold")
ax.text(0.9, 3.3, "$E_g$", fontsize=16, ha="center")
save(fig, "f_genrec.png")

# 8. ni vs T --------------------------------------------------------------------------
T = np.linspace(250, 450, 200); k = 8.62e-5; B = 7.3e15
ni = B * T ** 1.5 * np.exp(-1.12 / (2 * k * T))
fig, ax = plt.subplots(figsize=(7.5, 4.3))
ax.semilogy(T - 273.15, ni, color=E, lw=3)
for Tc in [300, 350, 400]:
    v = B * Tc ** 1.5 * np.exp(-1.12 / (2 * k * Tc))
    m, e = f"{v:.1e}".split("e+"); lab = f"{Tc} K: {m.replace('.', ',')}×10$^{{{int(e)}}}$"
    ax.plot(Tc - 273.15, v, "o", color=H, ms=9); ax.annotate(lab, (Tc - 273.15, v), textcoords="offset points", xytext=(-125, 8), fontsize=11)
ax.set_xlabel("Suhu (°C)"); ax.set_ylabel("$n_i$ silikon (cm$^{-3}$)"); ax.grid(True, which="both", alpha=0.25)
for s in ["top", "right"]: ax.spines[s].set_visible(False)
save(fig, "f_ni_T.png")

# 9/10. n-type and p-type band diagrams (corrected) ------------------------------------
def doped(kind, name):
    fig, ax = plt.subplots(figsize=(5.6, 5.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1, 5.6), 6.5, 2.8, color="#DCE8F5", ec=E, lw=2)); ax.text(7.7, 7.9, "$E_C$", fontsize=14)
    ax.add_patch(Rectangle((1, 0.5), 6.5, 2.8, color=BAND, ec=INK, lw=2)); ax.text(7.7, 2.9, "$E_V$", fontsize=14)
    xs = np.linspace(1.5, 7.0, 8)
    if kind == "n":
        ax.plot([1, 7.5], [5.15, 5.15], ls="--", color=INK); ax.text(7.7, 5.0, "$E_D$ (≈0,045 eV\ndi bawah $E_C$)", fontsize=10)
        for x in xs: ax.text(x, 5.15, "+", ha="center", va="center", fontsize=13, weight="bold", color="#9A7A00")
        for x in xs: ax.add_patch(Circle((x, 5.95), 0.17, color=E))
        ax.add_patch(Circle((4.25, 2.9), 0.17, fc="white", ec=H, lw=2))
        ax.text(4.25, 8.65, "banyak elektron (mayoritas)", ha="center", color=E, fontsize=11, weight="bold")
        ax.text(4.25, 0.05, "sedikit hole (minoritas)", ha="center", color=H, fontsize=11, weight="bold")
    else:
        ax.plot([1, 7.5], [3.75, 3.75], ls="--", color=INK); ax.text(7.7, 3.55, "$E_A$ (≈0,045 eV\ndi atas $E_V$)", fontsize=10)
        for x in xs: ax.text(x, 3.75, "–", ha="center", va="center", fontsize=15, weight="bold", color="#1E7A45")
        for x in xs: ax.add_patch(Circle((x, 2.9), 0.17, fc="white", ec=H, lw=2))
        ax.add_patch(Circle((4.25, 5.95), 0.17, color=E))
        ax.text(4.25, 8.65, "sedikit elektron (minoritas)", ha="center", color=E, fontsize=11, weight="bold")
        ax.text(4.25, 0.05, "banyak hole (mayoritas)", ha="center", color=H, fontsize=11, weight="bold")
    save(fig, name)
doped("n", "f_ntype_band.png"); doped("p", "f_ptype_band.png")

# 11. mass action bars -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.2))
groups = ["Si murni", "Tipe-n\n$N_D=10^{16}$", "Tipe-p\n$N_A=10^{16}$"]
nv = [1.5e10, 1e16, 2.25e4]; pv = [1.5e10, 2.25e4, 1e16]
x = np.arange(3); w = 0.36
ax.bar(x - w / 2, nv, w, color=E, label="elektron n"); ax.bar(x + w / 2, pv, w, color=H, label="hole p")
for i in range(3):
    for xx, vv in [(i - w / 2, nv[i]), (i + w / 2, pv[i])]:
        m, e = f"{vv:.3g}".split("e+")
        ax.text(xx, vv * 2, f"{m.replace('.', ',')}×10$^{{{int(e)}}}$", ha="center", fontsize=9)
ax.set_yscale("log"); ax.set_ylim(1e3, 1e18); ax.set_xticks(x); ax.set_xticklabels(groups)
ax.set_ylabel("konsentrasi (cm$^{-3}$)"); ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2)
ax.set_title("n·p = $n_i^2$ = 2,25×10$^{20}$ cm$^{-6}$ pada setiap kolom", fontsize=12, pad=34)
for s in ["top", "right"]: ax.spines[s].set_visible(False)
save(fig, "f_massaction.png")

# 12. drift -----------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.5)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((1.5, 1.5), 9, 3, fc="#EEF3F9", ec=INK, lw=2))
ax.text(0.9, 3, "+", fontsize=26, ha="center", va="center", color=H, weight="bold"); ax.text(11.1, 3, "–", fontsize=26, ha="center", va="center", color=E, weight="bold")
arrow(ax, 3, 5.2, 9, 5.2, lw=3); ax.text(6, 5.45, "medan listrik E", ha="center", fontsize=12)
rng = np.random.default_rng(3)
for (x, y) in rng.uniform([2, 1.8], [10, 4.2], (7, 2)):
    ax.add_patch(Circle((x, y), 0.17, color=E)); arrow(ax, x - 0.25, y, x - 0.95, y, c=E, ms=12)
for (x, y) in rng.uniform([2.5, 1.8], [10, 4.2], (6, 2)):
    ax.add_patch(Circle((x, y), 0.17, fc="white", ec=H, lw=2)); arrow(ax, x + 0.25, y, x + 0.95, y, c=H, ms=12)
arrow(ax, 3, 0.8, 9, 0.8, c="#2E7D32", lw=4); ax.text(6, 0.25, "arus konvensional I (elektron dan hole sama-sama menyumbang)", ha="center", fontsize=11, color="#2E7D32")
save(fig, "f_drift.png")

# 13. diffusion ----------------------------------------------------------------------------
fig = plt.figure(figsize=(9, 4.6))
ax = fig.add_axes([0.05, 0.38, 0.9, 0.58]); ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis("off")
ax.add_patch(Rectangle((0, 0), 10, 3, fc="#F7F9FC", ec=INK, lw=2))
rng = np.random.default_rng(1)
for _ in range(240):
    x = 10 * rng.random() ** 2.2; y = 3 * rng.random()
    ax.add_patch(Circle((x, y), 0.07, color=E))
arrow(ax, 3, 3.35, 8, 3.35, c=E, lw=3); ax.text(5.5, 3.55, "elektron berdifusi dari konsentrasi tinggi ke rendah", ha="center", fontsize=11, color=E)
ax2 = fig.add_axes([0.05, 0.08, 0.9, 0.26]); xx = np.linspace(0, 10, 100)
ax2.plot(xx, np.exp(-xx / 2.5), color=E, lw=3); ax2.set_xlim(0, 10); ax2.set_yticks([]); ax2.set_xticks([])
ax2.set_xlabel("posisi x"); ax2.set_ylabel("n(x)")
ax2.text(6.2, 0.55, "dn/dx < 0  →  fluks ke +x  →  arus $J_n$ ke –x", fontsize=11)
for s in ["top", "right"]: ax2.spines[s].set_visible(False)
save(fig, "f_diffusion.png")

# 14. bridge to pn junction ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.9)); ax.set_xlim(0, 12); ax.set_ylim(0, 5); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((1, 1), 5, 3, fc="#FBE3D6", ec=INK, lw=2)); ax.add_patch(Rectangle((6, 1), 5, 3, fc="#DCE8F5", ec=INK, lw=2))
ax.text(3.5, 4.3, "tipe-p", ha="center", fontsize=15, weight="bold", color=H); ax.text(8.5, 4.3, "tipe-n", ha="center", fontsize=15, weight="bold", color=E)
rng = np.random.default_rng(5)
for (x, y) in rng.uniform([1.3, 1.3], [5.7, 3.7], (14, 2)): ax.add_patch(Circle((x, y), 0.13, fc="white", ec=H, lw=2))
for (x, y) in rng.uniform([6.3, 1.3], [10.7, 3.7], (14, 2)): ax.add_patch(Circle((x, y), 0.13, color=E))
arrow(ax, 4.6, 2.5, 7.0, 2.5, c=H, lw=3); arrow(ax, 7.4, 1.6, 5.0, 1.6, c=E, lw=3)
ax.text(6, 0.35, "Difusi melintasi sambungan… lalu apa yang tertinggal? → Minggu 2: sambungan PN", ha="center", fontsize=12)
ax.text(6, 3.3, "?", fontsize=30, ha="center", weight="bold")
save(fig, "f_pn_bridge.png")

print("figures ok")
