import pygame

from entities.bullet import Bullet


class BulletManager:
    def __init__(self, game_state):
        self.game_state = game_state
        self.bullets = []      # list[Bullet]

    # ------------------------------------------
    # SPAWNING BULLETS
    # ------------------------------------------

    def spawn_bullet(self, pos, target, damage, speed=300, color=(255, 255, 0)):
        """Standard single-target bullet."""
        bullet = Bullet(pos, target, speed, damage, color)
        self.bullets.append(bullet)

    # def spawn_splash_bullet(self, pos, target, damage, splash_radius, speed=200):
    #     """AOE/splash damage projectile."""
    #     bullet = SplashBullet(pos, target, damage, splash_radius, speed)
    #     self.bullets.append(bullet)

    # ------------------------------------------
    # UPDATE & DRAW
    # ------------------------------------------

    def update(self, dt, enemies):
        for bullet in self.bullets[:]:
            bullet.update(dt)

            # If dead, handle any special effects
            if not bullet.active:
                # Splash bullet triggers splash logic
                # if isinstance(bullet, SplashBullet):
                #     bullet.apply_splash_damage(enemies)
                self.bullets.remove(bullet)

    def draw(self, screen):
        for bullet in self.bullets:
            bullet.draw(screen)
