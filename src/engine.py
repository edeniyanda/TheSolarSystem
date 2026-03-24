import numpy as np
from constants import G

def compute_accelerations(bodies):
    """Calculates the gravitational acceleration for all bodies."""
    n = len(bodies)
    accelerations = [np.zeros(2, dtype=np.float64) for _ in range(n)]
    
    for i in range(n):
        for j in range(i + 1, n):
            r_vec = bodies[j].position - bodies[i].position
            dist_sq = np.sum(r_vec**2)
            dist = np.sqrt(dist_sq)
            
            # Prevent division by zero / singularity
            if dist == 0:
                continue
                
            force_mag = G / dist_sq
            force_dir = r_vec / dist
            
            # a = F/m (mass of the *other* body determines acceleration)
            accelerations[i] += force_mag * bodies[j].mass * force_dir
            accelerations[j] -= force_mag * bodies[i].mass * force_dir
            
    return accelerations

def step_simulation(bodies, dt):
    """Advances the simulation by dt using Velocity Verlet integration."""
    for body in bodies:
        body.update_position(dt)
        
    new_accelerations = compute_accelerations(bodies)
    
    for i, body in enumerate(bodies):
        body.update_velocity(dt, new_accelerations[i])