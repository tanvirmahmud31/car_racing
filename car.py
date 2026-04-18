import pygame
import random
import math
from settings import *


# ── Shared car drawing helper ──────────────────────────────────────────────────
def draw_car(surface, cx, cy, w, h, body_color, roof_color, headlights=False):
    x, y = cx - w // 2, cy - h // 2
    pygame.draw.rect(surface, body_color, (x, y, w, h), border_radius=6)
    rx, ry = x + 5, y + 8
    rw, rh = w - 10, int(h * 0.50)
    pygame.draw.rect(surface, roof_color, (rx, ry, rw, rh), border_radius=4)
    glass = pygame.Surface((rw - 4, 12), pygame.SRCALPHA)
    glass.fill((100, 200, 255, 170))
    surface.blit(glass, (rx + 2, ry + 2))
    rear = pygame.Surface((rw - 4, 8), pygame.SRCALPHA)
    rear.fill((100, 200, 255, 170))
    surface.blit(rear, (rx + 2, ry + rh - 10))
    ww, wh = 8, 6
    for wx, wy in [
        (x - 2, y + 4), (x + w - ww + 2, y + 4),
        (x - 2, y + h - wh - 4), (x + w - ww + 2, y + h - wh - 4),
    ]:
        pygame.draw.rect(surface, (17, 17, 17), (wx, wy, ww, wh), border_radius=2)
    if headlights:
        pygame.draw.ellipse(surface, (255, 220, 60), (cx - 8, y - 11, 16, 9))


# ── Explosion particle ─────────────────────────────────────────────────────────
class Particle:
    def __init__(self, x, y):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 7)
        self.x = x + random.randint(-10, 10)
        self.y = y + random.randint(-10, 10)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.life = random.randint(20, EXPLOSION_FRAMES)
        self.max_life = self.life
        self.radius = random.randint(3, 8)
        self.color = random.choice([
            (255, 80,  20),
            (255, 180,  0),
            (255, 255, 80),
            (200,  50,  0),
        ])

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15          # gravity
        self.vx *= 0.95
        self.life -= 1

    def draw(self, surface):
        alpha = int(255 * self.life / self.max_life)
        r = max(1, int(self.radius * self.life / self.max_life))
        s = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color, alpha), (r, r), r)
        surface.blit(s, (int(self.x) - r, int(self.y) - r))


# ── Explosion ─────────────────────────────────────────────────────────────────
class Explosion:
    def __init__(self, x, y, count=30):
        self.particles = [Particle(x, y) for _ in range(count)]

    @property
    def alive(self):
        return len(self.particles) > 0

    def update(self):
        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, surface):
        for p in self.particles:
            p.draw(surface)


# ── Coin ──────────────────────────────────────────────────────────────────────
class Coin:
    def __init__(self):
        lane = random.randint(0, LANE_COUNT - 1)
        self.x = ROAD_LEFT + lane * LANE_WIDTH + LANE_WIDTH // 2
        self.y = -COIN_RADIUS * 2
        self.radius = COIN_RADIUS
        self.rect = pygame.Rect(0, 0, self.radius * 2, self.radius * 2)
        self._anim = 0

    def update(self, game_speed):
        self.y += game_speed
        self._anim += 0.15
        self.rect.center = (int(self.x), int(self.y))

    def draw(self, surface):
        # pulsing glow
        glow_r = self.radius + int(3 * abs(math.sin(self._anim)))
        glow_s = pygame.Surface((glow_r * 2 + 6, glow_r * 2 + 6), pygame.SRCALPHA)
        pygame.draw.circle(glow_s, (255, 215, 0, 60),
                           (glow_r + 3, glow_r + 3), glow_r + 3)
        surface.blit(glow_s, (int(self.x) - glow_r - 3, int(self.y) - glow_r - 3))
        # coin body
        pygame.draw.circle(surface, (255, 215, 0), (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(surface, (220, 170, 0), (int(self.x), int(self.y)), self.radius, 2)
        # $ sign
        font = pygame.font.SysFont("Arial", 12, bold=True)
        txt = font.render("$", True, (140, 90, 0))
        surface.blit(txt, (int(self.x) - txt.get_width() // 2,
                           int(self.y) - txt.get_height() // 2))


# ── PlayerCar ─────────────────────────────────────────────────────────────────
class PlayerCar:
    WIDTH  = 36
    HEIGHT = 60

    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT - 100
        self.rect = pygame.Rect(0, 0, self.WIDTH, self.HEIGHT)

    def update(self, keys):
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]:
            self.x = max(self.x - PLAYER_SPEED_X, ROAD_LEFT + self.WIDTH // 2 + 4)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x = min(self.x + PLAYER_SPEED_X, ROAD_RIGHT - self.WIDTH // 2 - 4)
        if keys[pygame.K_UP]    or keys[pygame.K_w]:
            self.y = max(self.y - PLAYER_SPEED_Y, SCREEN_HEIGHT // 2)
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]:
            self.y = min(self.y + PLAYER_SPEED_Y, SCREEN_HEIGHT - 40)
        self.rect.center = (int(self.x), int(self.y))

    def draw(self, surface):
        draw_car(surface, int(self.x), int(self.y),
                 self.WIDTH, self.HEIGHT,
                 PLAYER_COLOR, PLAYER_ROOF_COLOR, headlights=True)


# ── EnemyCar ──────────────────────────────────────────────────────────────────
class EnemyCar:
    WIDTH  = 36
    HEIGHT = 60

    def __init__(self):
        lane = random.randint(0, LANE_COUNT - 1)
        self.x = ROAD_LEFT + lane * LANE_WIDTH + LANE_WIDTH // 2
        self.y = -self.HEIGHT
        self.color = random.choice(ENEMY_COLORS)
        self.roof_color = tuple(max(0, c - 40) for c in self.color)
        self.rect = pygame.Rect(0, 0, self.WIDTH, self.HEIGHT)

    def update(self, game_speed):
        self.y += game_speed * 1.1
        self.rect.center = (int(self.x), int(self.y))

    def draw(self, surface):
        draw_car(surface, int(self.x), int(self.y),
                 self.WIDTH, self.HEIGHT,
                 self.color, self.roof_color)
