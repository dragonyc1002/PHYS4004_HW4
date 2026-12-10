import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import scipy.constants as const

# consts in SI units
k = const.k          # Boltzmann constant [J/K]
m_e = const.m_e      # Electron mass [kg]
h = const.h          # Planck constant [J*s]
eV = const.e         # 1 eV in Joules [J]

# hydrogen ionisation and balmer lmer n=2 parameters
chi_I = 13.6 * eV
Z_I = 2.0
Z_II = 1.0
P_e = 1.5            # Electron pressure [N/m^2 = Pa]

g1 = 2.0
g2 = 8.0
delta_E = 13.6 * (1.0 - 1.0 / 4.0) * eV  # E_2 - E_1 = 10.2 eV

T = np.linspace(5000, 25000, 1000)  # Temperature [K]

# boltzmann ratio N2 / N1 and fraction within neutral hydrogen (N_HI = N1 + N2)
n2_over_n1 = (g2 / g1) * np.exp(-delta_E / (k * T))
n2_over_nHI = n2_over_n1 / (1.0 + n2_over_n1)

# saha ratio N_HII / N_HI
saha_ratio = (
    (2.0 * k * T / P_e)
    * (Z_II / Z_I)
    * ((2.0 * np.pi * m_e * k * T) / (h**2)) ** 1.5
    * np.exp(-chi_I / (k * T))
)

# total fraction N2 / N_H,total
n2_over_Ntot = n2_over_nHI / (1.0 + saha_ratio)

fig, ax = plt.subplots(figsize=(9, 6), dpi=200)
ax.plot(T, n2_over_Ntot, color="#1f77b4", linewidth=2.2, label=r"$N_2 / N_{\mathrm{H,total}}$")

# display y-axis ticks in units of 10^{-6}
scale = 1e-6
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda val, pos: f"{val / scale:g}"))

ax.set_xlabel(r"Temperature $T$ ($\mathrm{K}$)", fontsize=12)
ax.set_ylabel(r"Fraction ($N_2 / N_{\mathrm{H,total}}$) [$10^{-6}$]", fontsize=12)
ax.set_xlim(5000, 25000)
ax.set_ylim(bottom=0)
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="best", fontsize=10)

plt.tight_layout()
plt.savefig("../assets/Figure_13.png", dpi=200)