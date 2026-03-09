# config.py

# === РАЗМЕРЫ ===
CELL = 64
WIDTH_CELLS = 16
HEIGHT_CELLS = 9
WIDTH = CELL * WIDTH_CELLS
HEIGHT = CELL * HEIGHT_CELLS

# === ИГРОВЫЕ НАСТРОЙКИ ===
FPS = 60
GROWTH_TIME = 1200  # ~20 секунд при 60 FPS
STAGE_2_AGE = 300   # ~5 секунд
STAGE_3_AGE = 600   # ~10 секунд

# === ТИПЫ КЛЕТОК ===
EMPTY = 0
TREE = 1
FARM_PLOT = 2
PLANTED = 3
STONE = 4
STAGE_1 = 5
STAGE_2 = 6
STAGE_3 = 7

# === ЦВЕТА (для отладки и fallback) ===
COLORS = {
    'BG': (21, 120, 0),
    'TEXT': (255, 255, 255),
    'MENU_BG': (50, 50, 50),
    'MENU_BORDER': (255, 255, 255),
    'SELECTION': (255, 255, 0),
    'ERROR': (255, 100, 100),
    'INACTIVE': (200, 200, 200),
}

# === СОСТОЯНИЯ ИГРЫ ===
STATE_GAME = 0
STATE_CRAFT = 1

# === РЕЦЕПТЫ КРАФТА ===
CRAFT_RECIPES = [
    {"name": "Мотыга", "cost_wood": 3, "cost_seeds": 0, "key": "hoe"},
    {"name": "Супер-семя", "cost_wood": 0, "cost_seeds": 5, "key": "super_seed"},
    {"name": "Забор", "cost_wood": 2, "cost_seeds": 0, "key": "fence"},
]

# === АССЕТЫ ===
ASSETS_DIR = "assets"
SOUND_DIR = "sound"
BGMUSIC_FILE = "background.mp3"