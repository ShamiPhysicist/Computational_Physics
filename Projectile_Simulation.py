import numpy as np

#Projectile Motion
u0 = float(input('Enter Particle Initial Velocity (m/s): '))
theata = np.deg2rad(float(input('Enter Angle with horizontal(Degree):' )))
g = 9.81
t0 = float(input('Enter Time till motion is observed: '))
t = np.linspace(0,t0,200)
x = u0*np.cos(theata)*t
y = t*u0*np.sin(theata)- 0.5*g*(t**2)
# ---->To find Hmax and its time ,Range<-----
print(f'Maximum height is {np.max(y)} and time at which it occurs is {t[np.argmax(y)][0]}' )
print('Rnage is ', x[np.where(y<0)][0])
