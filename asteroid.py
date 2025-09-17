import pygame
from constants import *
from circleshape import *
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        white_color = (255, 255, 255)
        pygame.draw.circle(screen, white_color, (int(self.position.x), int(self.position.y)), int(self.radius), 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        else:
            angle = random.uniform(20, 50)
            new_r = self.radius - ASTEROID_MIN_RADIUS
            x, y = self.position.x, self.position.y
            a1 = Asteroid(x, y, new_r)
            a1.velocity = self.velocity.rotate(angle)
            a2 = Asteroid(x, y, new_r)
            a2.velocity = self.velocity.rotate(-angle)  
            self.kill()      
