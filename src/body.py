import numpy as np
from collections import deque

class CelestialBody:
    def __init__(self, name, mass, position, velocity, radius, color):
        self.name = name
        self.mass = mass
        self.position = np.array(position, dtype=np.float64)
        self.velocity = np.array(velocity, dtype=np.float64)
        self.acceleration = np.zeros(2, dtype=np.float64)
        self.radius = radius
        self.color = color
        
        # Store orbit trail (max 500 points to save memory)
        self.trail = deque(maxlen=500)

    def update_position(self, dt):
        self.trail.append(self.position.copy())
        self.position += self.velocity * dt + 0.5 * self.acceleration * (dt ** 2)

    def update_velocity(self, dt, new_acceleration):
        self.velocity += 0.5 * (self.acceleration + new_acceleration) * dt
        self.acceleration = new_acceleration