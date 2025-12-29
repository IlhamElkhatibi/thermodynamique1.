import matplotlib.pyplot as plt
def exple(a):
    P=2*a
    return P
P=[]
t=[]
for i in range(300,320,1):
    P.append(exple(i))
    t.append(i)
print(t,P)
plt.scatter(t,P)
plt.show()
    
    