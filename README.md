# 2D Car Racing Game (Pygame)

Top-down car racing game — **one touch = instant Game Over!**

## Project Structure

```
car_racing_game/
├── main.py           # Game loop, collision, coins, speed alerts
├── settings.py       # All constants
├── car.py            # PlayerCar, EnemyCar, Coin, Explosion/Particle
├── road.py           # Scrolling road, dashed lanes, trees
├── hud.py            # Score, speed bar, coin count, high score panel
├── high_score.json   # Auto-created on first play
├── requirements.txt
└── .vscode/
    ├── launch.json
    └── settings.json
```

## Setup in VS Code

```bash
# 1. Open folder in VS Code
File → Open Folder → car_racing_game/

# 2. Create virtual environment (terminal: Ctrl+`)
python -m venv .venv
.venv\Scripts\activate       # Windows
source .venv/bin/activate    # Mac / Linux

# 3. Install pygame
pip install -r requirements.txt

# 4. Run
python main.py   OR press F5
```

## Controls

| Key | Action |
|-----|--------|
| ← / A | Steer left |
| → / D | Steer right |
| ↑ / W | Move up |
| ↓ / S | Move down |
| Space | Restart after Game Over |

## New Features

| Feature | Details |
|---------|---------|
| **Instant Game Over** | One collision → big explosion → Game Over screen |
| **Speed Bar** | Green→yellow→red bar shows how fast you are going |
| **Auto Speed Up** | Every 4 seconds speed increases, "⚡ Speed Up!" alert pops up |
| **Coins** | Gold `$` coins on the road — collect for +50 points |
| **Explosion** | Particle burst on crash |
| **High Score** | Saved to `high_score.json`, shown on HUD and Game Over screen |
| **New Record** | "── NEW RECORD! ──" shown if you beat your best |
