import zipfile
import matplotlib.pyplot as plt
import numpy as np

ZIP_PATH = "../summary-25-struct.zip"
STEP = 60 # taking step 60
STRUCT_FILE = f"structure_{STEP:05d}.txt"

RADIUS_COL = 1
LUM_COL = 19

with zipfile.ZipFile(ZIP_PATH, "r") as zf:
  with zf.open(STRUCT_FILE) as f:
    sdata = np.loadtxt(f)

radius = sdata[:, RADIUS_COL]
lum = sdata[:, LUM_COL]

order = np.argsort(radius)
r_sorted = radius[order]
l_sorted = lum[order]

fig, ax = plt.subplots(figsize=(8.5, 5.5), dpi=200)
ax.plot(r_sorted, l_sorted, color="#1f77b4", linewidth=2.0, label=f"Step {STEP:05d}")

ax.set_xlabel(r"Radius ($R_\odot$)", fontsize=12)
ax.set_ylabel(r"Luminosity ($L_\odot$)", fontsize=12)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="upper right", fontsize=9.5)

plt.tight_layout()
plt.savefig("../assets/Figure_7.png", dpi=200)