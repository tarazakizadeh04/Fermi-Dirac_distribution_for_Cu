# """
# Project name: Fermi-Dirac distribution for Cu
# Temperature: 0K , 300 K 
# Tara Zakizadeh - 405111101
# AUT- Nov 28
# """
import numpy as np
import matplotlib.pyplot as plt

k_B=8.617e-5 #eV/K
mu=7 #eV #this chemical potential(mu) is for Cu

eps=np.linspace(0, 10, 1000)

#T=0 K
f_0=np.where(eps<mu, 1.0, 0.0)

#T=300 K
f_300=1.0/(np.exp((eps-mu)/(k_B*300))+1.0)

plt.plot(eps, f_0,color='blue',linewidth=2, label="T = 0 K")
plt.plot(eps, f_300, "--", color="red", linewidth=2, label="T = 300 K")
plt.title("Fermi-Dirac distribution for Cu",fontsize=16)
plt.xlabel(r"$\epsilon$ (eV)", fontsize=16)
plt.ylabel(r"$f_{FD}(\epsilon, T)$",fontsize=16)
plt.legend()
plt.grid(True)
plt.show()
