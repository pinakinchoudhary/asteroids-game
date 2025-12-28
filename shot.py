import pygame
from circleshape import CircleShape
from typing import override
from constants import LINE_WIDTH, SHOT_RADIUS 

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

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
