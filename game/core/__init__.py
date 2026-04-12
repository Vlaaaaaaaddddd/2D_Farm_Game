"""Базовые системы: константы, события, утилиты."""
from game.core.enums import *
from game.config.config import CELL, WIDTH, HEIGHT
from game.core.events import *
from game.core.errors import Errors, Messages

__all__ = [
    # Из enums
    "CellType",
    "GameState",
    "PlantStage",
    "ResourceType",
    # Константы 
    "CELL",
    "WIDTH_CELLS",
    "HEIGHT_CELLS",
    "WIDTH",
    "HEIGHT",
    "FPS",
    "GROWTH_TIME",
    "STAGE_2_AGE",
    "STAGE_3_AGE",
    "TREE_SPAWN_CHANCE",
    "STONE_SPAWN_CHANCE",
    "RANDOM_TREE_CHANCE",
    "FOREST_SPREAD_CHANCE",
    "FOREST_SPREAD_INTERVAL",
    "FOREST_SPREAD_RANGE",
    "SEED_DROP_CHANCE",
    # UI константы
    "MENU_BORDER_WIDTH",
    "MENU_TITLE_Y_OFFSET",
    "MENU_HINT_Y_OFFSET",
    "MENU_HINT_X_OFFSET",
    "MENU_ITEM_X_OFFSET",
    "MENU_ITEM_Y_OFFSET",
    "MENU_ITEM_Y_START",
    "HUD_PADDING",
    "HUD_BG_COLOR",
    "EVENT_PADDING",
    "EVENT_LINE_HEIGHT",
    "EVENT_MARGIN",
    "SHOP_BALANCE_X_OFFSET",
    "SHOP_BALANCE_Y_OFFSET",
    "SHOP_ITEM_Y_START",
    "COLORS",
    "ASSETS_DIR",
    "SOUND_DIR",
    "BGMUSIC_FILE",
    "BGMUSIC_VOLUME",
    "TEXTURE_FILES",
    # Из events
    "GameEvent",
    "EventManager",
    # Из errors
    "Errors",
    "Messages",
]
