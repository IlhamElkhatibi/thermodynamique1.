import numpy as np
import matplotlib.pyplot as plt
T=313.15
P=7
R=8.314
Pc=1.1353E+07
Tc=405.4
w=0.256
Tr=300
ac=0.45724((R**2*Tc**2)/Pc)
bc=0.07780((R*Tc)/Pc)
K=0.37464+(1.54226* w)-0.26992( w**2)
alpha=[1+K(1-Tr**0.5)]**2
(T)= ac*alpha
print(ac)
print(bc)
print (K)
print((T))


