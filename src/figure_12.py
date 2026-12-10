import numpy as np
import matplotlib.pyplot as plt
import scipy.constants as const

# consts in SI units
k = const.k          # Boltzmann constant [J/K]
m_e = const.m_e      # Electron mass [kg]
h = const.h          # Planck constant [J*s]
eV = const.e         # 1 eV in Joules [J]

# helium ionization parameters
chi_I = 24.6 * eV    # He I -> He II ionization energy [J]
chi_II = 54.4 * eV   # He II -> He III ionization energy [J]
Z_I = 1.0            # Partition function of He I
Z_II = 2.0           # Partition function of He II
Z_III = 1.0          # Partition function of He III
P_e = 150.0          # Electron pressure [N/m^2 = Pa]

T = np.linspace(5000, 50000, 1000)  # Temperature [K]

# saha ratios, r1 = N_HeII / N_HeI, r2 = N_HeIII / N_HeII
prefactor = (2.0 * k * T / P_e) * ((2.0 * np.pi * m_e * k * T) / (h**2))**1.5
r1 = prefactor * (Z_II / Z_I) * np.exp(-chi_I / (k * T))
r2 = prefactor * (Z_III / Z_II) * np.exp(-chi_II / (k * T))

# relative weights normalized to N_HeI = 1
w1 = 1.0
w2 = r1
w3 = r1 * r2
w_tot = w1 + w2 + w3

frac_HeI = w1 / w_tot
frac_HeII = w2 / w_tot
frac_HeIII = w3 / w_tot

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(T, frac_HeI, color="#1f77b4", linewidth=2.2, label=r"$N_{\mathrm{He\,I}} / N_{\mathrm{He,total}}$")
ax.plot(T, frac_HeII, color="#2ca02c", linewidth=2.2, label=r"$N_{\mathrm{He\,II}} / N_{\mathrm{He,total}}$")
ax.plot(T, frac_HeIII, color="#d62728", linewidth=2.2, label=r"$N_{\mathrm{He\,III}} / N_{\mathrm{He,total}}$")
ax.axhline(0.5, color="0.45", linestyle="--", linewidth=1.1, label="50% Ionization (0.5)")

ax.set_xlabel("Temperature $T$ [K]", fontsize=12)
ax.set_ylabel("Fraction ($N / N_{\\mathrm{He,total}}$)", fontsize=12)
ax.set_xlim(5000, 50000)
ax.set_ylim(-0.03, 1.05)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="center right", fontsize=10)

plt.tight_layout()
plt.savefig("../assets/Figure_12.png", dpi=200)