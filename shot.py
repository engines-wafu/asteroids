from circleshape import *
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius

    def rotate(self, rotation):
        self.position += rotation

    def draw(self, screen):
        pygame.draw.circle(screen, pygame.Color('white'), self.position, SHOT_RADIUS, 2)

    def update(self, dt):
        self.position += self.velocity * dt
