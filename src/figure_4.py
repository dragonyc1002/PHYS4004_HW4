import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('../summary.txt')
age_gyr = data[:, 1] / 1e9
L_pp = data[:, 19]

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(age_gyr, L_pp, color='#1f77b4', linewidth=1.8)
ax.set_xlabel('Age (Gyr)', fontsize=12)
ax.set_ylabel(r'Luminosity pp chain ($L_{\mathrm{pp}} / L_\odot$)', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig('../assets/Figure_4.png', dpi=200)