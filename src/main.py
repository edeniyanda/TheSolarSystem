import pygame
import numpy as np
from constants import *
from body import CelestialBody
from engine import step_simulation, compute_accelerations

def create_solar_system():
    # Real data: Mass (kg), Position (m), Velocity (m/s)
    sun = CelestialBody("Sun", 1.98892e30, [0, 0], [0, 0], 30, YELLOW)
    earth = CelestialBody("Earth", 5.9742e24, [-1 * AU, 0], [0, 29.783e3], 10, BLUE)
    mars = CelestialBody("Mars", 6.39e23, [-1.524 * AU, 0], [0, 24.077e3], 8, RED)
    
    return [sun, earth, mars]

def main():
    pygame.init()
    width, height = 1200, 800
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Open-Source Solar System Simulation")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("comicsans", 16)

    bodies = create_solar_system()
    
    # Initialize initial accelerations
    initial_accels = compute_accelerations(bodies)
    for i, body in enumerate(bodies):
        body.acceleration = initial_accels[i]

    # Camera state
    camera_offset = np.array([width / 2, height / 2], dtype=np.float64)
    zoom = 1.0
    is_dragging = False
    last_mouse_pos = (0, 0)

    running = True
    while running:
        clock.tick(60) # 60 FPS cap
        screen.fill((10, 10, 20)) # Dark space background

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click to pan
                    is_dragging = True
                    last_mouse_pos = event.pos
                elif event.button == 4: # Scroll up to zoom in
                    zoom *= 1.1
                elif event.button == 5: # Scroll down to zoom out
                    zoom *= 0.9
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    is_dragging = False
            elif event.type == pygame.MOUSEMOTION:
                if is_dragging:
                    dx = event.pos[0] - last_mouse_pos[0]
                    dy = event.pos[1] - last_mouse_pos[1]
                    camera_offset += np.array([dx, dy])
                    last_mouse_pos = event.pos

        # Physics Step
        step_simulation(bodies, TIMESTEP)

        # Rendering
        for body in bodies:
            # Transform position to screen space
            screen_x = body.position[0] * SCALE * zoom + camera_offset[0]
            screen_y = body.position[1] * SCALE * zoom + camera_offset[1]

            # Render Trail
            if len(body.trail) > 1:
                trail_points = []
                for p in body.trail:
                    tx = p[0] * SCALE * zoom + camera_offset[0]
                    ty = p[1] * SCALE * zoom + camera_offset[1]
                    trail_points.append((tx, ty))
                pygame.draw.lines(screen, body.color, False, trail_points, 1)

            # Render Body
            drawn_radius = max(2, int(body.radius * zoom))
            pygame.draw.circle(screen, body.color, (int(screen_x), int(screen_y)), drawn_radius)
            
            # Render Label
            name_text = font.render(body.name, 1, WHITE)
            screen.blit(name_text, (screen_x + drawn_radius + 5, screen_y - name_text.get_height()/2))

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()