# config.py

# Размеры
CELL = 64
WIDTH_CELLS = 16
HEIGHT_CELLS = 9
WIDTH = CELL * WIDTH_CELLS
HEIGHT = CELL * HEIGHT_CELLS

# Игровые настройки
GROWTH_TIME = 200
FPS = 10

# Типы клеток
EMPTY = 0
TREE = 1
FARM_PLOT = 2
PLANTED = 3
STONE = 4
STAGE_1 = 5
STAGE_2 = 6
STAGE_3 = 7

# Цвета
COLORS = {
    EMPTY: (200, 200, 200),
    TREE: (0, 150, 0),
    FARM_PLOT: (150, 100, 50),
    PLANTED: (0, 255, 0),
    STONE: (100, 100, 100),
    STAGE_1: (180, 255, 180),
    STAGE_2: (140, 230, 140),
    STAGE_3: (100, 200, 100),
    'BG': (21, 255, 0),
    'GRID_BORDER': (230, 230, 230),
    'PLAYER': (255, 0, 0),
    'TEXT': (255, 255, 255),
    'MENU_BG': (50, 50, 50),
    'MENU_BORDER': (255, 255, 255),
    'SELECTION': (255, 255, 0),
    'ERROR': (255, 100, 100),
    'INACTIVE': (200, 200, 200)
}

# Состояния игры
STATE_GAME = 0
STATE_CRAFT = 1

# Рецепты крафта
CRAFT_RECIPES = [
    {"name": "Мотыга", "cost_wood": 3, "cost_seeds": 0, "key": "hoe"},
    {"name": "Супер-Семя", "cost_wood": 0, "cost_seeds": 5, "key": "super_seed"},
    {"name": "Забор", "cost_wood": 2, "cost_seeds": 0, "key": "fence"},
]