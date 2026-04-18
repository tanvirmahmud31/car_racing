import pygame
from settings import *


class Road:
    DASH_LEN   = 30
    DASH_GAP   = 25
    DASH_CYCLE = DASH_LEN + DASH_GAP   # 55 px

    def __init__(self):
        self._offset = 0.0   # scrolling offset for dashed lines
        self._trees  = self._init_trees()

    # ── Public API ─────────────────────────────────────────────────────────────
    def update(self, game_speed):
        self._offset = (self._offset + game_speed) % self.DASH_CYCLE
        for t in self._trees:
            t["y"] += game_speed * 0.6
            if t["y"] > SCREEN_HEIGHT + 60:
                import random
                t["y"] = -60
                # keep same side
                if t["x"] < ROAD_LEFT:
                    t["x"] = 30 + random.randint(0, 70)
                else:
                    t["x"] = ROAD_RIGHT + 10 + random.randint(0, 70)

    def draw(self, surface):
        self._draw_grass_stripes(surface)
        self._draw_trees(surface)
        self._draw_road(surface)
        self._draw_lane_dashes(surface)

    # ── Private ────────────────────────────────────────────────────────────────
    def _init_trees(self):
        import random
        trees = []
        for i in range(8):
            side_left = (i % 2 == 0)
            x = 30 + random.randint(0, 70) if side_left else ROAD_RIGHT + 10 + random.randint(0, 70)
            y = i * (SCREEN_HEIGHT // 8)
            trees.append({"x": x, "y": y})
        return trees

    def _draw_grass_stripes(self, surface):
        stripe_h = SCREEN_HEIGHT // 6
        colors   = [(45, 90, 39), (55, 110, 47)]
        for s in range(6):
            c = colors[s % 2]
            pygame.draw.rect(surface, c, (0, s * stripe_h, ROAD_LEFT, stripe_h))
            pygame.draw.rect(surface, c, (ROAD_RIGHT, s * stripe_h, SCREEN_WIDTH - ROAD_RIGHT, stripe_h))

    def _draw_road(self, surface):
        pygame.draw.rect(surface, ROAD_COLOR, (ROAD_LEFT, 0, ROAD_WIDTH, SCREEN_HEIGHT))
        pygame.draw.line(surface, ROAD_EDGE_COLOR, (ROAD_LEFT, 0), (ROAD_LEFT, SCREEN_HEIGHT), 2)
        pygame.draw.line(surface, ROAD_EDGE_COLOR, (ROAD_RIGHT, 0), (ROAD_RIGHT, SCREEN_HEIGHT), 2)

    def _draw_lane_dashes(self, surface):
        for lane in range(1, LANE_COUNT):
            lx = ROAD_LEFT + lane * LANE_WIDTH
            y = -self.DASH_CYCLE + self._offset
            while y < SCREEN_HEIGHT:
                pygame.draw.line(surface, LANE_LINE_COLOR,
                                 (lx, int(y)),
                                 (lx, int(y + self.DASH_LEN)), 2)
                y += self.DASH_CYCLE

    def _draw_trees(self, surface):
        for t in self._trees:
            _draw_tree(surface, int(t["x"]), int(t["y"]))


def _draw_tree(surface, tx, ty):
    # Trunk
    pygame.draw.rect(surface, (74, 55, 40), (tx - 5, ty, 10, 30))
    # Lower foliage
    pts1 = [(tx, ty - 30), (tx - 20, ty + 10), (tx + 20, ty + 10)]
    pygame.draw.polygon(surface, (45, 122, 45), pts1)
    # Upper foliage
    pts2 = [(tx, ty - 50), (tx - 15, ty - 10), (tx + 15, ty - 10)]
    pygame.draw.polygon(surface, (58, 154, 58), pts2)
