import random
from typing import override
import pygame
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    @override
    def draw(self, screen: pygame.Surface):
        _ = pygame.draw.circle(surface=screen,
                               color="white",
                               center=self.position,
                               radius=self.radius,
                               width=LINE_WIDTH)

    @override
    def update(self, dt: float):
        self.position += (self.velocity * dt)

    def split(self):
        # Always destroy this asteroid first
        self.kill()

        # If already at minimum size, do not spawn children
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log the split event
        log_event("asteroid_split")

        # Random angle between 20–50 degrees
        angle = random.uniform(20, 50)

        # Create two new velocity vectors rotated in opposite directions
        vel_1 = self.velocity.rotate(angle)
        vel_2 = self.velocity.rotate(-angle)

        # New radius for child asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn the new asteroids at the same position
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Give them slightly higher speed
        asteroid_1.velocity = vel_1 * 1.2
        asteroid_2.velocity = vel_2 * 1.2
