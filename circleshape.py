import pygame
from typing import override

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, radius: float) -> None:
        if hasattr(self, 'containers'):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
        self.radius: float = radius

    @override
    def draw(self, screen: pygame.Surface):
        pass

    @override
    def update(self, dt: float):
        pass

    def collides_with(self, other):
        if self.position.distance_to(other.position) > self.radius + other.radius:
            return False
        else:
            return True
