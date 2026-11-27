# Fermi-Dirac Distribution for Cu at 0 K and 300 K

A Python script plotting the quantum Fermi-Dirac occupation function for conduction electrons in Copper ($\mathrm{Cu}$) at $T = 0\ \mathrm{K}$ and $T = 300\ \mathrm{K}$ within the Sommerfeld free-electron model.

## Model & Formulation

Using energy $\epsilon \in [0, 10]\ \mathrm{eV}$ and chemical potential $\mu = 7\ \mathrm{eV}$ for $\mathrm{Cu}$, the Fermi-Dirac distribution is evaluated as

$$f_{\mathrm{FD}}(\epsilon, T) = \frac{1}{\exp\!\left(\dfrac{\epsilon - \mu}{k_B T}\right) + 1}$$

with Boltzmann constant $k_B = 8.617 \times 10^{-5}\ \mathrm{eV/K}$:

- At $T = 0\ \mathrm{K}$, $f_{\mathrm{FD}}(\epsilon, 0) = 1$ for $\epsilon < \mu$ and $0$ for $\epsilon \ge \mu$.
- At $T = 300\ \mathrm{K}$, thermal excitation broadens the transition around $\epsilon = \mu$.