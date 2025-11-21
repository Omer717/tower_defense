import pygame

from settings import GAME_FONT_NAME
from ui.wave_announcement import WaveAnnouncement


class GameUI:
    def __init__(self, game_state, event_bus, font_name=GAME_FONT_NAME, font_size=20):
        self.game_state = game_state
        self.font = pygame.font.Font(font_name, font_size)
        self.padding = 10
        self.line_height = font_size + 15  # spacing between lines

        self.heart_img = pygame.image.load(
            "assets/icons/heart.png").convert_alpha()
        self.heart_img = pygame.transform.scale(
            self.heart_img, (24, 24))  # adjust size

        self.coin_img = pygame.image.load(
            "assets/icons/coin.png").convert_alpha()
        self.coin_img = pygame.transform.scale(self.coin_img, (24, 24))

        self.wave_announcement = WaveAnnouncement(
            event_bus, pygame.font.Font(font_name, 50))

    def update(self, dt):
        self.wave_announcement.update(dt)

    def draw(self, screen):
        x = self.padding
        y = self.padding

        # --- Health ---
        screen.blit(self.heart_img, (x, y))
        health_text = self.font.render(
            str(self.game_state.health), True, (255, 0, 0))
        # slight vertical offset looks better
        screen.blit(health_text, (x + 30, y + 4))
        y += self.line_height

        # --- Money ---
        screen.blit(self.coin_img, (x, y))

        money_text = self.font.render(
            str(self.game_state.money), True, (255, 255, 0))
        screen.blit(money_text, (x + 30, y + 4))
        y += self.line_height

        # --- Wave ---
        wave_text = self.font.render(
            f"Wave: {self.game_state.wave}", True, (0, 255, 0))
        screen.blit(wave_text, (x, y + 4))
        y += self.line_height

        # --- Selected Tower ---
        if self.game_state.selected_tower:
            tower = self.game_state.selected_tower
            tower_info_text = self.font.render(
                f"Selected Tower: ({tower.tile_x}, {tower.tile_y})", True, (0, 255, 255))
            screen.blit(tower_info_text, (x, y))
            y += self.line_height

        self.wave_announcement.draw(screen)
