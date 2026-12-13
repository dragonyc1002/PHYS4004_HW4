import matplotlib.pyplot as plt
import numpy as np

data = np.loadtxt("../summary-25.txt")

gyr = data[:, 1] / 1e6 # 1-based Col 2 (t in Gyr)
L_pp = data[:, 18]  # 1-based Col 19 (LPP, L_sun)
L_cno = data[:, 19]  # 1-based Col 20 (LCNO, L_sun)
Xc = data[:, 10]  # 1-based Col 11 (Xc)

ms_end_idx = int(np.where(Xc < 1e-4)[0][0])

eps = 1e-6

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)

ax.plot(
    gyr,
    np.maximum(L_pp, eps),
    color="#1f77b4",
    linewidth=2.0,
    linestyle="--",
    label=r"PP chain ($L_{\mathrm{PP}}$)",
)
ax.plot(
    gyr,
    np.maximum(L_cno, eps),
    color="#d62728",
    linewidth=2.0,
    label=r"CNO cycle ($L_{\mathrm{CNO}}$)",
)

ax.set_yscale("log")
ax.set_ylim(bottom=eps)
ax.set_xlabel("Age (Gyr)", fontsize=12)
ax.set_ylabel(r"Luminosity ($L_\odot$)", fontsize=12)
ax.grid(True, which="major", linestyle="--", alpha=0.4)
ax.legend(loc="lower right", fontsize=9.5)

plt.tight_layout()
plt.savefig("../assets/Figure_6.png", dpi=200)