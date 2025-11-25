from entities.towers.base_tower import BaseTower


class RapidFireTower(BaseTower):
    def __init__(self, tile_x, tile_y):
        super().__init__(tile_x, tile_y)
        self.fire_rate = 3
        self.damage = 2
        self.bullet_speed = 350
