import pygame
from entities.bullets.bullet import Bullet


class SplashBullet(Bullet):
    def __init__(self, start_pos, target_enemy, radius, speed=200, damage=5, color=(10, 10, 10)):
        super().__init__(start_pos, target_enemy, speed, damage, color)
        self.radius = radius

    def on_hit(self, enemies):
        for e in enemies:
            if e.is_alive and self.position.distance_to(e.position) < self.radius:
                e.take_damage(self.damage)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (150, 150, 150),
            (int(self.position.x), int(self.position.y)),
            self.radius,
            width=1
        )

        return super().draw(screen)
