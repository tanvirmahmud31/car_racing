# ── Screen ─────────────────────────────────────────────────────────────────────
SCREEN_WIDTH  = 680
SCREEN_HEIGHT = 520
FPS           = 60

# ── Road ───────────────────────────────────────────────────────────────────────
ROAD_LEFT  = 130
ROAD_RIGHT = 550
ROAD_WIDTH = ROAD_RIGHT - ROAD_LEFT
LANE_COUNT = 3
LANE_WIDTH = ROAD_WIDTH // LANE_COUNT

# ── Speed ──────────────────────────────────────────────────────────────────────
INITIAL_SPEED    = 3.0
MIN_SPEED        = 2.0
MAX_SPEED        = 18.0
ACCEL            = 0.08    # speed gain per frame while UP held
DECEL            = 0.05    # speed loss per frame when UP released

# ── Colors ─────────────────────────────────────────────────────────────────────
GRASS_COLOR      = (45,  90,  39)
ROAD_COLOR       = (45,  45,  45)
ROAD_EDGE_COLOR  = (85,  85,  85)
LANE_LINE_COLOR  = (255, 255, 255)
WHITE            = (255, 255, 255)
BLACK            = (0,   0,   0)
YELLOW           = (255, 220,  40)
ORANGE           = (255, 140,   0)

ENEMY_COLORS = [
    (231,  76,  60),
    ( 52, 152, 219),
    (243, 156,  18),
    (155,  89, 182),
    ( 26, 188, 156),
    ( 46, 204, 113),
    (236,  64, 122),
    (  0, 188, 212),
]

# ── Player ─────────────────────────────────────────────────────────────────────
PLAYER_COLOR       = (231,  76,  60)
PLAYER_ROOF_COLOR  = (192,  57,  43)
PLAYER_SPEED_X     = 5.0

# ── Coins ──────────────────────────────────────────────────────────────────────
COIN_RADIUS      = 10
COIN_COLOR       = (255, 215,   0)
COIN_SCORE       = 50
COIN_SPAWN_RATE  = 180

# ── Explosion ──────────────────────────────────────────────────────────────────
EXPLOSION_FRAMES = 45
