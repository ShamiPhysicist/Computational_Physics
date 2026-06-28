import numpy as np

#Free Fall Simulation
t = np.linspace(0,5,100) #Time of Motion
h = 100 - 0.5*9.8*(t**2)

# Max , Min height and Time of reaching ground
print ('Maximum height is' , np.max(h))
print ('Minimum height is' , np.min(h))
print ('time at which ball hits ground', t[np.where(h<=0)][0])
