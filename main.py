import pygame
import sys
import json
import os
from settings import *
from car import PlayerCar, EnemyCar, Coin, Explosion
from road import Road
from hud import HUD

HIGH_SCORE_FILE = "high_score.json"


def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        try:
            with open(HIGH_SCORE_FILE) as f:
                return json.load(f).get("high_score", 0)
        except Exception:
            pass
    return 0


def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        json.dump({"high_score": score}, f)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("2D Car Racing – Hold UP to accelerate!")
    clock  = pygame.time.Clock()

    high_score = load_high_score()

    road       = Road()
    player     = PlayerCar()
    hud        = HUD()

    enemies     = []
    coins       = []
    explosions  = []
    spawn_timer = 0
    coin_timer  = 0
    score       = 0
    coin_count  = 0
    game_speed  = INITIAL_SPEED
    frame       = 0
    game_state  = "playing"
    crash_timer = 0
    float_texts = []

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_state == "over":
                    main()
                    return

        # ── Update ──────────────────────────────────────────────
        if game_state == "playing":
            frame += 1
            score += int(game_speed * 0.3)

            keys = pygame.key.get_pressed()

            # ── Player-controlled speed ──────────────────────────
            accelerating = keys[pygame.K_UP] or keys[pygame.K_w]
            if accelerating:
                game_speed = min(game_speed + ACCEL, MAX_SPEED)
            else:
                game_speed = max(game_speed - DECEL, MIN_SPEED)

            # ── Lateral / vertical movement ──────────────────────
            if keys[pygame.K_LEFT]  or keys[pygame.K_a]:
                player.x = max(player.x - PLAYER_SPEED_X,
                               ROAD_LEFT + player.WIDTH // 2 + 4)
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player.x = min(player.x + PLAYER_SPEED_X,
                               ROAD_RIGHT - player.WIDTH // 2 - 4)
            if keys[pygame.K_DOWN]  or keys[pygame.K_s]:
                player.y = min(player.y + 3.5, SCREEN_HEIGHT - 40)
            player.rect.center = (int(player.x), int(player.y))

            road.update(game_speed)

            # spawn enemies (faster spawn at higher speed)
            spawn_rate = max(30, int(110 - game_speed * 5))
            spawn_timer += 1
            if spawn_timer >= spawn_rate:
                enemies.append(EnemyCar())
                spawn_timer = 0

            for e in enemies:
                e.update(game_speed)
            enemies = [e for e in enemies if e.rect.top < SCREEN_HEIGHT + 80]

            # coins
            coin_timer += 1
            if coin_timer >= COIN_SPAWN_RATE:
                coins.append(Coin())
                coin_timer = 0
            for c in coins:
                c.update(game_speed)
            coins = [c for c in coins if c.rect.top < SCREEN_HEIGHT + 40]

            for c in list(coins):
                if player.rect.inflate(-4, -4).colliderect(c.rect):
                    coins.remove(c)
                    score += COIN_SCORE
                    coin_count += 1
                    float_texts.append([f"+{COIN_SCORE}", player.x, player.y - 20, 255, -2])

            # ── Collision → instant Game Over ────────────────────
            for e in enemies:
                if player.rect.inflate(-10, -10).colliderect(e.rect.inflate(-10, -10)):
                    explosions.append(Explosion(player.x, player.y, count=45))
                    game_state  = "crash"
                    crash_timer = EXPLOSION_FRAMES
                    if score > high_score:
                        high_score = score
                        save_high_score(high_score)
                    break

        elif game_state == "crash":
            crash_timer -= 1
            road.update(game_speed * 0.2)
            for expl in explosions:
                expl.update()
            if crash_timer <= 0:
                game_state = "over"

        # float score texts
        for ft in float_texts:
            ft[2] += ft[4]
            ft[3] = max(0, ft[3] - 6)
        float_texts = [ft for ft in float_texts if ft[3] > 0]

        for expl in explosions:
            expl.update()
        explosions = [expl for expl in explosions if expl.alive]

        # ── Draw ────────────────────────────────────────────────
        screen.fill(GRASS_COLOR)
        road.draw(screen)

        if game_state in ("playing", "crash"):
            for coin in coins:
                coin.draw(screen)
            for e in enemies:
                e.draw(screen)
            if game_state == "playing":
                player.draw(screen)

        for expl in explosions:
            expl.draw(screen)

        # floating +score texts
        font_ft = pygame.font.SysFont("Arial", 18, bold=True)
        for ft in float_texts:
            surf = font_ft.render(ft[0], True, (255, 220, 0))
            surf.set_alpha(ft[3])
            screen.blit(surf, (int(ft[1]) - surf.get_width() // 2, int(ft[2])))

        hud.draw(screen, score, int(game_speed * 20), game_speed, high_score, coin_count)

        # acceleration indicator (top centre)
        _draw_accel_indicator(screen, game_speed,
                              keys[pygame.K_UP] or keys[pygame.K_w]
                              if game_state == "playing" else False)

        if game_state == "over":
            draw_game_over(screen, score, high_score, coin_count)

        pygame.display.flip()


def _draw_accel_indicator(screen, game_speed, accelerating):
    font = pygame.font.SysFont("Arial", 16, bold=True)
    if accelerating:
        color = (80, 255, 80)
        msg   = "▲  ACCELERATING"
    elif game_speed > MIN_SPEED + 0.1:
        color = (255, 180, 40)
        msg   = "▼  BRAKING"
    else:
        color = (160, 160, 160)
        msg   = "—  IDLE SPEED"
    surf = font.render(msg, True, color)
    screen.blit(surf, (SCREEN_WIDTH // 2 - surf.get_width() // 2, 10))


def draw_game_over(screen, score, high_score, coins):
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 205))
    screen.blit(overlay, (0, 0))

    f_big   = pygame.font.SysFont("Arial", 58, bold=True)
    f_med   = pygame.font.SysFont("Arial", 28, bold=True)
    f_small = pygame.font.SysFont("Arial", 22)

    new_record = score > 0 and score >= high_score
    lines = [
        (f_big,   "GAME OVER",                        (231, 76, 60)),
        (f_med,   "YOU CRASHED!  💥",                 (255, 140, 0)),
        (f_small, f"Score      :  {score}",            (255, 255, 255)),
        (f_small, f"High Score :  {high_score}",       (255, 215, 0)),
        (f_small, f"Coins      :  {coins}",            (200, 240, 100)),
        (f_small, "★  NEW RECORD! ★" if new_record else "", (255, 215, 0)),
        (f_small, "Press SPACE to restart",            (160, 160, 160)),
    ]

    y = SCREEN_HEIGHT // 2 - 140
    for font, text, color in lines:
        if not text:
            y += 8
            continue
        surf = font.render(text, True, color)
        screen.blit(surf, (SCREEN_WIDTH // 2 - surf.get_width() // 2, y))
        y += surf.get_height() + 8


if __name__ == "__main__":
    main()
