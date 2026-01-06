import Circleshape
import pygame
import constants
import logger
import random

class Asteroid(Circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return

        logger.log_event("asteroid_split")
        angle = random.uniform(20, 50)
        child1_dir = self.velocity.rotate(angle)
        child2_dir = self.velocity.rotate(-angle)
        new_rad = self.radius - constants.ASTEROID_MIN_RADIUS

        ast1 = Asteroid(self.position[0], self.position[1], new_rad)
        ast1.velocity = child1_dir * 1.2
        ast2 = Asteroid(self.position[0], self.position[1], new_rad)
        ast2.velocity = child2_dir * 1.2
