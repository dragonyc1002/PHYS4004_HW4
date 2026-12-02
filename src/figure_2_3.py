import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('../summary.txt')
age_gyr = data[:, 1] / 1e9
logR = data[:, 4]
logTeff = data[:, 5]

# plot a
fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(age_gyr, logR, color='#1f77b4', linewidth=1.8)
ax.set_xlabel('Age (Gyr)', fontsize=12)
ax.set_ylabel(r'$\mathrm{Log}_{10}\ \mathrm{Radius}\ (R/R_\odot)$', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig('../assets/Figure_2.png', dpi=200)
plt.close(fig)

# plot b
fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(age_gyr, logTeff, color='#d62728', linewidth=1.8)
ax.set_xlabel('Age (Gyr)', fontsize=12)
ax.set_ylabel(r'$\mathrm{Log}_{10}\ \mathrm{Surface\ Temperature}\ (T_{\mathrm{eff}}\ /\ \mathrm{K})$', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig('../assets/Figure_3.png', dpi=200)
plt.close(fig)