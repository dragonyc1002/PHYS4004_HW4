import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("../summary.txt")
age_gyr = data[:, 1] / 1e9  # cln 1: [yr] -> [Gyr]

L_pp = data[:, 19]
L_cno = data[:, 20]
L_3a = data[:, 22]

# fractional contributions among the three nuclear channels
total_nuc = L_pp + L_cno + L_3a
f_pp = np.divide(L_pp, total_nuc, out=np.zeros_like(L_pp), where=total_nuc > 0)
f_cno = np.divide(L_cno, total_nuc, out=np.zeros_like(L_cno), where=total_nuc > 0)
f_3a = np.divide(L_3a, total_nuc, out=np.zeros_like(L_3a), where=total_nuc > 0)

eps = 1e-4

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.5), dpi=200)

# left
ax1.plot(age_gyr, np.maximum(L_pp, eps), color="#1f77b4", linewidth=2.0, label=r"pp chain ($L_{\mathrm{pp}}$)")
ax1.plot(age_gyr, np.maximum(L_cno, eps), color="#2ca02c", linewidth=2.0, label=r"CNO cycle ($L_{\mathrm{CNO}}$)")
ax1.plot(age_gyr, np.maximum(L_3a, eps), color="#d62728", linewidth=2.0, label=r"Triple-alpha ($L_{3\alpha}$)")
ax1.set_yscale("log")
ax1.set_ylim(bottom=eps)
ax1.set_xlabel("Star Age [Gyr]", fontsize=11)
ax1.set_ylabel(r"Luminosity [$L_\odot$]", fontsize=11)
ax1.grid(True, which="major", linestyle="--", alpha=0.4)
ax1.legend(loc="best", fontsize=9)

# right
zoom_mask = age_gyr >= 11.85
ax2.plot(age_gyr[zoom_mask], f_pp[zoom_mask], color="#1f77b4", linewidth=2.0, label=r"pp share ($f_{\mathrm{pp}}$)")
ax2.plot(age_gyr[zoom_mask], f_cno[zoom_mask], color="#2ca02c", linewidth=2.0, label=r"CNO share ($f_{\mathrm{CNO}}$)")
ax2.plot(age_gyr[zoom_mask], f_3a[zoom_mask], color="#d62728", linewidth=2.0, label=r"3$\alpha$ share ($f_{3\alpha}$)")
ax2.axhline(0.5, color="0.4", linestyle=":", linewidth=1.2, label="Majority threshold (0.5)")
ax2.set_xlim(11.85, age_gyr.max() + 0.01)
ax2.set_ylim(-0.03, 1.05)
ax2.set_xlabel("Star Age [Gyr]", fontsize=11)
ax2.set_ylabel("Share of Combined Nuclear Luminosity", fontsize=11)
ax2.grid(True, linestyle="--", alpha=0.4)
ax2.legend(loc="upper left", fontsize=8.5, framealpha=0.92)

plt.tight_layout()
plt.savefig("../assets/Figure_5.png", dpi=200)