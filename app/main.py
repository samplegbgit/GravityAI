from simulator import gravity_force, escape_velocity

m1 = float(input("Mass 1 (kg): "))
m2 = float(input("Mass 2 (kg): "))
distance = float(input("Distance between centers (m): "))

force = gravity_force(m1, m2, distance)

print("\nGravitational Force:", force, "N")

planet_mass = float(input("\nPlanet Mass (kg): "))
planet_radius = float(input("Planet Radius (m): "))

velocity = escape_velocity(planet_mass, planet_radius)

print("Escape Velocity:", round(velocity, 2), "m/s")