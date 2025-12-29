#Z3 − 0.9775Z2 + 0.1664Z − 0.003758 = 0 eq cubique
import numpy as np
solutions = np.roots([1, -0.9775, 0.1664, -0.003758])
print("solutions = ", solutions)
T = 300
Z = 0.042
P = 10 * 10**5
R = 8.314
M = 44.1 * 10**-3
Vm = (Z*R*T) / P
Pv = M / Vm
print("Vm = ", Vm)
print("Pv = ", Pv)

