import numpy as np
import matplotlib.pyplot as plt
import scipy.constants as const

# consts in SI units
k = const.k          # Boltzmann constant [J/K]
m_e = const.m_e      # Electron mass [kg]
h = const.h          # Planck constant [J*s]
eV = const.e         # 1 eV in Joules [J]

chi_I = 13.6 * eV    # Ionization energy of H I -> H II [J]
Z_I = 2.0            # Partition function of H I
Z_II = 1.0           # Partition function of H II
P_e = 150.0          # Electron pressure [N/m^2 = Pa]

T = np.linspace(3000, 30000, 1000)  # Temperature [K]

# saha equation, N_II / N_I = (2 k T / P_e) * (Z_II / Z_I) * (2 pi m_e k T / h^2)^(3/2) * exp(-chi_I / (k T))
saha_ratio = (2.0 * k * T / P_e) * (Z_II / Z_I) * ((2.0 * np.pi * m_e * k * T) / (h**2))**1.5 * np.exp(-chi_I / (k * T))

frac_HII = saha_ratio / (1.0 + saha_ratio)
frac_HI = 1.0 / (1.0 + saha_ratio)

# find temperatures where frac_HII crosses 0.1, 0.5, 0.9
for thresh in [0.1, 0.5, 0.9]:
    idx = np.argmin(np.abs(frac_HII - thresh))
    print(f"N_HII/N_total ~ {thresh:.1f} at T ≈ {T[idx]:.0f} K (exact: {frac_HII[idx]:.4f})")

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(T, frac_HI, color="#1f77b4", linewidth=2.2, label=r"$N_{\mathrm{H\,I}} / N_{\mathrm{H,total}}$")
ax.plot(T, frac_HII, color="#d62728", linewidth=2.2, label=r"$N_{\mathrm{H\,II}} / N_{\mathrm{H,total}}$")
ax.axhline(0.5, color="0.45", linestyle="--", linewidth=1.1, label="50% Ionization (0.5)")

ax.set_xlabel("Temperature $T$ [K]", fontsize=12)
ax.set_ylabel("Fraction ($N / N_{\\mathrm{H,total}}$)", fontsize=12)
ax.set_xlim(3000, 30000)
ax.set_ylim(-0.03, 1.05)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="center right", fontsize=10)

plt.tight_layout()
plt.savefig("../assets/Figure_11.png", dpi=200)