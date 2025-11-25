from entities.towers.base_tower import BaseTower


class SplashTower(BaseTower):
    def __init__(self, tile_x, tile_y):
        super().__init__(tile_x, tile_y)
        self.color = (180, 50, 50)
        self.fire_rate = 0.5
        self.damage = 8
        self.bullet_speed = 200
        self.range = 70
        self.splash_radius = 30

    def shoot(self, target, bullet_manager):
        bullet_manager.spawn_splash_bullet(
            self.position, target, self.damage, self.splash_radius
        )
