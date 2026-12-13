import zipfile
import matplotlib.pyplot as plt
import numpy as np

ZIP_PATH = "../summary-25-struct.zip"
STEP = 60 # taking step 60
STRUCT_FILE = f"structure_{STEP:05d}.txt"

R_IDX = 1  # Col 2: r (R_sun)
EPS_NUC_IDX = 19  # Col 20: eps_nuc (W/kg)
EPS_PP_IDX = 20  # Col 21: eps_PP (W/kg)
EPS_CNO_IDX = 21  # Col 22: eps_CNO (W/kg)

with zipfile.ZipFile(ZIP_PATH, "r") as zf:
  with zf.open(STRUCT_FILE) as f:
    sdata = np.loadtxt(f)

r = sdata[:, R_IDX]
eps_nuc = sdata[:, EPS_NUC_IDX]
eps_pp = sdata[:, EPS_PP_IDX]
eps_cno = sdata[:, EPS_CNO_IDX]

ratio_cno = np.divide(
    eps_cno, eps_nuc, out=np.zeros_like(eps_cno), where=eps_nuc > 0
)
ratio_pp = np.divide(
    eps_pp, eps_nuc, out=np.zeros_like(eps_pp), where=eps_nuc > 0
)

# sorting radii
order = np.argsort(r)
r_s = r[order]
rcno_s = ratio_cno[order]
rpp_s = ratio_pp[order]

cross_idx = np.where(np.diff(np.sign(rcno_s - 0.5)) != 0)[0]
r_50 = None
if len(cross_idx) > 0:
  k = cross_idx[0]
  r_50 = np.interp(0.5, [rcno_s[k + 1], rcno_s[k]], [r_s[k + 1], r_s[k]])

fig, ax = plt.subplots(figsize=(9, 5.8), dpi=200)
ax.plot(
    r_s,
    rcno_s,
    color="#d62728",
    linewidth=2.0,
    label=r"$\epsilon_{\mathrm{CNO}}/\epsilon_{\mathrm{nuc}}$",
)
ax.plot(
    r_s,
    rpp_s,
    color="#1f77b4",
    linewidth=2.0,
    linestyle="--",
    label=r"$\epsilon_{\mathrm{PP}}/\epsilon_{\mathrm{nuc}}$",
)
ax.axhline(0.5, color="0.45", linestyle=":", linewidth=1.2, label="50%")

if r_50 is not None:
  ax.axvline(
      r_50,
      color="#2ca02c",
      linestyle="-.",
      linewidth=1.4,
      label=rf"$\epsilon_{{\mathrm{{CNO}}}}/\epsilon_{{\mathrm{{nuc}}}} = 50\%$ at $r \approx {r_50:.2f}\,R_\odot$",
  )

ax.set_xlabel(r"Radius ($R_\odot$)", fontsize=11)
ax.set_ylabel(
    r"$\epsilon_{\mathrm{CNO}}/\epsilon_{\mathrm{nuc}}$  &  $\epsilon_{\mathrm{PP}}/\epsilon_{\mathrm{nuc}}$",
    fontsize=11,
)
ax.set_xlim(0, 5.0)
ax.set_ylim(-0.04, 1.06)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="center right", fontsize=9)

plt.tight_layout()
plt.savefig("../assets/Figure_8.png", dpi=200)