import pygame
import constants
import logger
import Player
import Asteroid
import AsteroidField
import sys
import Shot

def main():
    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.Player.containers = (updatable, drawable)
    Asteroid.Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.AsteroidField.containers = (updatable)
    Shot.Shot.containers = (updatable, drawable, shots)

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    gameclock = pygame.time.Clock()
    dt = 0
    player = Player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    spawner = AsteroidField.AsteroidField()

    while True:
        logger.log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(player):
                logger.log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if ast.collides_with(shot):
                    logger.log_event("asteroid_shot")
                    shot.kill()
                    ast.split()
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = gameclock.tick(60) / 1000





















if __name__ == "__main__":
    main()
