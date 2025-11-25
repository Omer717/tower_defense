import pygame
from pygame.math import Vector2


class Bullet:
    def __init__(self, start_pos, target_enemy, speed=200, damage=5, color=(255, 255, 0)):
        self.position = Vector2(start_pos)
        self.target = target_enemy
        self.speed = speed          # pixels per second
        self.damage = damage
        self.color = color
        self.active = True

    def update(self, dt):
        if not self.active or not self.target.is_alive():
            self.active = False
            return

        direction = self.target.position - self.position
        distance = direction.length()

        if distance <= self.speed * dt:
            # Hit the target
            self.target.take_damage(self.damage)
            self.active = False
        else:
            direction = direction.normalize()
            self.position += direction * self.speed * dt

    def draw(self, screen):
        pygame.draw.circle(
            screen, self.color, (int(self.position.x), int(self.position.y)), 4)
