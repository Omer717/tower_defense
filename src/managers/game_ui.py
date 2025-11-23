import pygame

from events.game_event import GameEvent
from settings import GAME_FONT_NAME, SCREEN_HEIGHT, SCREEN_WIDTH
from ui.button import Button
from ui.wave_announcement import WaveAnnouncement


class GameUI:
    def __init__(self, game_state, event_bus, font_name=GAME_FONT_NAME, font_size=20):
        self.game_state = game_state
        self.font = pygame.font.Font(font_name, font_size)
        self.padding = 10
        self.line_height = font_size + 15  # spacing between lines

        self.event_bus = event_bus

        self.heart_img = pygame.image.load(
            "assets/icons/heart.png").convert_alpha()
        self.heart_img = pygame.transform.scale(
            self.heart_img, (24, 24))  # adjust size

        self.coin_img = pygame.image.load(
            "assets/icons/coin.png").convert_alpha()
        self.coin_img = pygame.transform.scale(self.coin_img, (24, 24))

        self.wave_announcement = WaveAnnouncement(
            event_bus, pygame.font.Font(font_name, 50))

        self.start_waves_button = Button(
            x=SCREEN_WIDTH - 300,
            y=SCREEN_HEIGHT - 100,
            w=250,
            h=50,
            text="Start Waves",
            on_click=self.notify_start_game,
            font=self.font
        )

        self.event_bus.subscribe(GameEvent.WAVE_STARTED, self.on_wave_started)
        self.event_bus.subscribe(
            GameEvent.WAVE_COMPLETED, self.on_wave_completed)

    def on_wave_started(self, _):
        self.start_waves_button.set_text("Running..")
        self.start_waves_button.set_enabled(False)

    def on_wave_completed(self, _):
        self.start_waves_button.set_text("Next Wave")
        self.start_waves_button.set_enabled(True)

    def notify_start_game(self):
        self.game_state.wave_manager.next_wave()

    def update(self, dt, events):
        self.wave_announcement.update(dt)
        self.start_waves_button.update(events)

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
        self.start_waves_button.draw(screen)
