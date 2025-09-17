import pygame
from constants import *
from circleshape import *

class Shot(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        white_color = (255, 255, 255)
        pygame.draw.circle(screen, white_color, (int(self.position.x), int(self.position.y)), SHOT_RADIUS, 2)

    def update(self, dt):
        self.position += self.velocity * dt