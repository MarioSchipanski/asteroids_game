import pygame
import sys

from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *


def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH, "\nScreen height:", SCREEN_HEIGHT)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    # Grouping

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = updatable, drawable
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    asteroid = pygame.sprite.Group()
    Asteroid.containers = (asteroid, updatable, drawable)

    asteroid_field = pygame.sprite.Group()
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    # Game loop

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for drawable_object in drawable:
            drawable_object.draw(screen)

        updatable.update(dt)

        #Collision detection
        for rock in asteroid:

            if player.collides_with(rock):
                log_event("player_hit")
                print("Collision detected between player and asteroid at positions:",
                      player.position, rock.position)
                print("Game Over!")
                sys.exit()

            for shot in shots:

                if shot.collides_with(rock):
                    log_event("asteroid_shot")
                    rock.split()
                    shot.kill()

        pygame.display.flip()

        dt = clock.tick(60) / 1000.0    # Limit to 60 FPS

if __name__ == "__main__":
    main()
