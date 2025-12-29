#Calcul de presion de Van Dr Waals
import numpy as np
T = 300
V = 1
n = 2
a = 3.658
b = 0.04267
R = 0.08314
P = (n*R*T) / V
print("P = ", P)
P_vdw = ((n*R*T)/(V-n*b)) - (n**2*a)/(V**2)
print("P_vdw = ", P_vdw)

#Tracer P en fct de T entre 300K et 320K avec un Pas
import matplotlib.pyplot as plt
def exple(T):
    P = ((R*T)/(V-b))-(a/V**2)
    return P
P =[]
T =[]
for i in range (300,321,1):
    P.append(exple(i))
    T.append(i)
print("Températures :", T)
print("Pressions :", P)
plt.scatter(T,P)
plt.xlabel("Température (K)")
plt.ylabel("Pression")
plt.title("Variation de pression en fct de la température")
plt.show()


import matplotlib.pyplot as plt
a=(1, 2, 3, 4, 5)
b=(2, 3, 4, 5, 6)
plt.plot(a,b)
plt.show()

    


