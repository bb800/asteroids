import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "green", self.position, self.radius, 2)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        spawn_angle = random.uniform(20, 50)
        new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        child_asteroid_a = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        child_asteroid_a.velocity = self.velocity.rotate(-spawn_angle) * 1.2
        child_asteroid_b = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        child_asteroid_b.velocity = self.velocity.rotate(spawn_angle) * 1.2

    def update(self, dt):
        self.position += self.velocity * dt
