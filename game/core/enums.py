"""Перечисления и константы игры."""
from enum import Enum, auto


class CellType(Enum):
    """Типы клеток игрового мира."""
    EMPTY = 0
    TREE = 1
    FARM_PLOT = 2
    PLANTED = 3
    STONE = 4
    STAGE_1 = 5
    STAGE_2 = 6
    STAGE_3 = 7


class GameState(Enum):
    """Состояния игры."""
    GAME = 0
    CRAFT = 1
    SHOP = 2


class PlantStage(Enum):
    """Стадии роста растения."""
    NONE = -1
    STAGE_1 = 0
    STAGE_2 = 300
    STAGE_3 = 600
    MATURE = 1200


# === КОНФИГУРАЦИЯ ===
CELL = 64
WIDTH_CELLS = 16
HEIGHT_CELLS = 9
WIDTH = CELL * WIDTH_CELLS
HEIGHT = CELL * HEIGHT_CELLS

FPS = 60
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

FOREST_SPREAD_CHANCE = 0.003
FOREST_SPREAD_INTERVAL = 480
RANDOM_TREE_CHANCE = 0.00015

# === ЦВЕТА ===
COLORS = {
    'BG': (21, 120, 0),
    'TEXT': (255, 255, 255),
    'MENU_BG': (50, 50, 50),
    'MENU_BORDER': (255, 255, 255),
    'SELECTION': (255, 255, 0),
    'ERROR': (255, 100, 100),
    'INACTIVE': (200, 200, 200),
    'BALANCE': (255, 215, 0),
}

# === АССЕТЫ ===
ASSETS_DIR = "game/assets/images"
SOUND_DIR = "game/assets/sounds"
BGMUSIC_FILE = "background.mp3"
BGMUSIC_VOLUME = 0.5


class TextureType(Enum):
    """Типы текстур."""
    GRASS = 'grass.png'
    FARM_PLOT = 'farm_plot.png'
    TREE = 'tree.png'
    STONE = 'stone.png'
    STAGE1 = 'stage1.png'
    STAGE2 = 'stage2.png'
    STAGE3 = 'stage3.png'
    CHARACTER = 'character_front.png'


# Словарь для загрузки текстур: ключ → имя файла
TEXTURE_FILES = {
    'grass': 'grass.png',
    'farm_plot': 'farm_plot.png',
    'tree': 'tree.png',
    'stone': 'stone.png',
    'stage1': 'stage1.png',
    'stage2': 'stage2.png',
    'stage3': 'stage3.png',
    'character': 'character_front.png',
}
