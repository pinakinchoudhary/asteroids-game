from logger import log_state
import pygame
from player import Player
from constants import SCREEN_HEIGHT, SCREEN_WIDTH

def main():
    # initialization
    _ = pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # groups
    updatable, drawable = pygame.sprite.Group(), pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)

    # FPS
    clock = pygame.time.Clock()
    dt = 0


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        _ = screen.fill(color="black")

        for item in drawable:
            item.draw(screen=screen)
        for item in updatable:
            item.update(dt)

        _ = pygame.display.flip()


        # FPS
        delta = clock.tick(60)
        dt = delta/1000

if __name__ == "__main__":
    main()
