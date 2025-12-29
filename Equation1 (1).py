import numpy as np

# Constantes du CO2
a_CO2 = 0.3658
b_CO2 = 4.367e-5

# Conditions
T = 300
P = 50e5
R = 8.314

# Coefficients du polynôme cubique
A = 1
B = -(b_CO2 + (R * T) / P)
C = a_CO2 / P
D = -(a_CO2 * b_CO2) / P

# Résolution
V = np.roots([A, B, C, D])
print("Toutes les racines :", V)

# Filtrer les solutions réelles et positives
V_reel = [v.real for v in V if abs(v.imag) < 1e-6 and v.real > 0]
print("Volumes physiques :", V_reel)
