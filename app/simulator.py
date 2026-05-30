import math

G = 6.67430e-11

def gravity_force(m1, m2, r):
    return (G * m1 * m2) / (r ** 2)

def escape_velocity(mass, radius):
    return math.sqrt((2 * G * mass) / radius)