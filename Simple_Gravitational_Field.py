import numpy as np

#Project 4 : Gravitational Field, masses are 5,8,3 at -2,1,4 (on x axis) respectively.
x = np.linspace(-10,10,1000)
m = np.array([5,8,3])
xi = np.array([-2,1,4])
X = np.outer(x, np.ones(3))
ri = X-xi
print(np.size(x))

G=1 #For simplicity but IRL 6.67 x 10^-11
g = -G*m*ri/((ri)**3)
print(np.sum(g, axis=0))
