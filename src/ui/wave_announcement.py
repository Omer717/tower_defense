import pygame

from events.game_event import GameEvent


class WaveAnnouncement:
    def __init__(self, event_bus, font, duration=1.5):
        self.font = font
        self.duration = duration
        self.text = None
        self.timer = 0
        self.alpha = 255

        event_bus.subscribe(
            GameEvent.WAVE_STARTED, lambda wave: self.announce(f"WAVE {wave} STARTED"))
        event_bus.subscribe(
            GameEvent.WAVE_COMPLETED, lambda wave: self.announce(f"WAVE {wave} CLEARED"))
        event_bus.subscribe(GameEvent.GAME_WON,
                            lambda _: self.announce("GAME WON!"))

    def announce(self, message):
        self.text = self.font.render(message, True, (255, 255, 255))
        self.timer = self.duration
        self.alpha = 255

    def update(self, dt):
        if self.timer > 0:
            self.timer -= dt

            # Start fading out after half the time
            if self.timer < self.duration / 2:
                fade_ratio = self.timer / (self.duration / 2)
                self.alpha = int(255 * fade_ratio)
                self.text.set_alpha(self.alpha)  # type: ignore

    def draw(self, screen):
        if self.timer <= 0 or self.text is None:
            return

        screen_w, screen_h = screen.get_size()
        rect = self.text.get_rect(center=(screen_w // 2, screen_h // 5))

        screen.blit(self.text, rect)
