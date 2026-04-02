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


class ResourceType(str, Enum):
    """
    Типы ресурсов.
    
    Использование:
        if resource == ResourceType.WOOD:
        storage.add(ResourceType.SEEDS, 5)
    """
    WOOD = "wood"
    SEEDS = "seeds"
    COINS = "coins"
    HOE = "hoe"
    FENCE = "fence"
    SUPER_SEED = "super_seed"


# === ВИДЕО ===
CELL = 64
WIDTH_CELLS = 16
HEIGHT_CELLS = 9
WIDTH = CELL * WIDTH_CELLS
HEIGHT = CELL * HEIGHT_CELLS
FPS = 60

# === БАЛАНС ИГРЫ ===
# Рост растений
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

# Генерация мира
TREE_SPAWN_CHANCE = 0.1       # 10% шанс дерева
STONE_SPAWN_CHANCE = 0.2      # 20% шанс камня (после дерева)
RANDOM_TREE_CHANCE = 0.00015  # Случайное появление дерева

# Распространение леса
FOREST_SPREAD_CHANCE = 0.003
FOREST_SPREAD_INTERVAL = 480
FOREST_SPREAD_RANGE = 2

# Шансы действий
SEED_DROP_CHANCE = 0.5        # 50% шанс выпадения семян при рубке дерева

# === UI КОНСТАНТЫ ===
# Меню
MENU_BORDER_WIDTH = 3
MENU_TITLE_Y_OFFSET = 20
MENU_HINT_Y_OFFSET = 30
MENU_HINT_X_OFFSET = 80
MENU_ITEM_X_OFFSET = 40
MENU_ITEM_Y_OFFSET = 40
MENU_ITEM_Y_START = 80

# HUD
HUD_PADDING = 5
HUD_BG_COLOR = (0, 0, 0)

# События
EVENT_PADDING = 5
EVENT_LINE_HEIGHT = 25
EVENT_MARGIN = 10

# ShopMenu
SHOP_BALANCE_X_OFFSET = 140
SHOP_BALANCE_Y_OFFSET = 55
SHOP_ITEM_Y_START = 100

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
    # Цвета событий
    'EVENT_SUCCESS': (100, 255, 100),  # Зелёный
    'EVENT_ERROR': (255, 100, 100),    # Красный
    'EVENT_INFO': (255, 255, 100),     # Жёлтый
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


# Словарь для загрузки текстур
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
