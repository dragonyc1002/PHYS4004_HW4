import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('../summary.txt')
age_gyr = data[:, 1] / 1e9
logL = data[:, 3]
Xc = data[:, 10]
Yc = data[:, 11]

ms_idx = np.argmin(np.abs(Xc - 0.35))
tams_idx = np.where(Xc < 1e-4)[0][0]
he_ign_idx = tams_idx + np.where(Yc[tams_idx:] < 0.95)[0][0]
rgb_idx = tams_idx + np.argmax(logL[tams_idx:he_ign_idx])
cheb_idx = rgb_idx + np.argmin(np.abs(Yc[rgb_idx:] - 0.5))

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(age_gyr, logL, color='#1f77b4', linewidth=1.8, label='Evolutionary Track')

stages = [
    (ms_idx, 'Main Sequence', (-10, 12), '#2ca02c'),
    (rgb_idx, 'Red Giant', (-95, 8), '#d62728'),
    (cheb_idx, 'Core He Burning', (-65, -22), '#ff7f0e'),
]

for idx, label, offset, color in stages:
    ax.scatter(age_gyr[idx], logL[idx], color=color, edgecolor='black', s=65, zorder=5)
    ax.annotate(
        label,
        xy=(age_gyr[idx], logL[idx]),
        xytext=offset,
        textcoords='offset points',
        fontsize=10,
        fontweight='bold',
        color=color,
        bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor=color, alpha=0.9),
        arrowprops=dict(arrowstyle='->', color='black', lw=1.0),
        zorder=6,
    )

ax.set_xlabel('Age (Gyr)', fontsize=12)
ax.set_ylabel(r'$\mathrm{Log}_{10}\ \mathrm{Luminosity}\ (L/L_\odot)$', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig('../assets/Figure_1.png', dpi=200)