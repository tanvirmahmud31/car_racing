import pygame
from settings import *


class HUD:
    BAR_W = 160
    BAR_H = 16

    def __init__(self):
        self._font    = pygame.font.SysFont("Arial", 16, bold=True)
        self._font_sm = pygame.font.SysFont("Arial", 13)
        self._font_hint = pygame.font.SysFont("Arial", 12)

    def draw(self, surface, score, speed_kmh, game_speed, high_score, coins):
        panel = pygame.Surface((190, 122), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 155))
        surface.blit(panel, (8, 32))

        y = 38
        for label in [
            f"Score     : {score}",
            f"High Score: {high_score}",
            f"Coins     : {coins}",
            f"Speed     : {speed_kmh} km/h",
        ]:
            surf = self._font.render(label, True, WHITE)
            surface.blit(surf, (16, y))
            y += surf.get_height() + 3

        # Speed bar
        bx, by = 16, y + 4
        ratio = min((game_speed - MIN_SPEED) / (MAX_SPEED - MIN_SPEED), 1.0)
        pygame.draw.rect(surface, (60, 60, 60), (bx, by, self.BAR_W, self.BAR_H), border_radius=4)
        if ratio > 0:
            if ratio < 0.5:
                r, g = int(510 * ratio), 200
            else:
                r, g = 255, int(200 * (1 - (ratio - 0.5) * 2))
            fill_w = max(4, int(self.BAR_W * ratio))
            pygame.draw.rect(surface, (r, g, 0), (bx, by, fill_w, self.BAR_H), border_radius=4)
        pygame.draw.rect(surface, WHITE, (bx, by, self.BAR_W, self.BAR_H), 1, border_radius=4)
        lbl = self._font_sm.render("SPEED", True, (200, 200, 200))
        surface.blit(lbl, (bx + self.BAR_W + 6, by))

        # Bottom hint
        hint = self._font_hint.render(
            "Hold ↑/W = Accelerate  |  Release = Brake  |  One crash = Game Over!",
            True, (150, 150, 150))
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, SCREEN_HEIGHT - 18))
