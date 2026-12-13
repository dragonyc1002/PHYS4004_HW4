import zipfile
import matplotlib.pyplot as plt
import numpy as np

ZIP_PATH = "../summary-25-struct.zip"
STEP = 60 # taking step 60
STRUCT_FILE = f"structure_{STEP:05d}.txt"

R_IDX = 1  # Col 2: r (R_sun)
T_IDX = 5  # Col 6: T (K)
EPS_NUC_IDX = 19  # Col 20: eps_nuc (W/kg)
EPS_CNO_IDX = 21  # Col 22: eps_CNO (W/kg)

with zipfile.ZipFile(ZIP_PATH, "r") as zf:
  with zf.open(STRUCT_FILE) as f:
    sdata = np.loadtxt(f)

r = sdata[:, R_IDX]
T_1e6 = sdata[:, T_IDX] / 1e6
eps_nuc = sdata[:, EPS_NUC_IDX]
eps_cno = sdata[:, EPS_CNO_IDX]

ratio_cno = np.divide(
    eps_cno, eps_nuc, out=np.zeros_like(eps_cno), where=eps_nuc > 0
)

# sorting radii, temp
order = np.argsort(r)
r_s = r[order]
T_1e6_s = T_1e6[order]
rcno_s = ratio_cno[order]

cross_idx = np.where(np.diff(np.sign(rcno_s - 0.5)) != 0)[0]
r_50 = np.interp(
    0.5,
    [rcno_s[cross_idx[0] + 1], rcno_s[cross_idx[0]]],
    [r_s[cross_idx[0] + 1], r_s[cross_idx[0]]],
)
T_1e6_at_r50 = np.interp(r_50, r_s, T_1e6_s)

fig, ax = plt.subplots(figsize=(9, 5.8), dpi=200)
ax.plot(
    r_s,
    T_1e6_s,
    color="#1f77b4",
    linewidth=2.0,
    label=r"Temperature $T$ ($10^6\ \mathrm{K}$)",
)
ax.axhline(
    15.0,
    color="#ff7f0e",
    linestyle=":",
    linewidth=1.4,
    label=r"$15 \times 10^6\ \mathrm{K}$ reference",
)
ax.axvline(
    r_50,
    color="#2ca02c",
    linestyle="-.",
    linewidth=1.4,
    label=rf"$r_{{50\%}} \approx {r_50:.2f}\,R_\odot$ ($T \approx {T_1e6_at_r50:.2f} \times 10^6\ \mathrm{{K}}$)",
)
ax.scatter(
    [r_50], [T_1e6_at_r50], color="#d62728", edgecolor="black", s=65, zorder=5
)

ax.set_xlabel(r"Radius ($R_\odot$)", fontsize=11)
ax.set_ylabel(r"Temperature ($\times 10^6\ \mathrm{K}$)", fontsize=11)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="upper right", fontsize=9)

plt.tight_layout()
plt.savefig("../assets/Figure_9.png", dpi=200)