"""Перечисления игры"""
from enum import Enum


class CellType(Enum):
    EMPTY = 0
    TREE = 1
    FARM_PLOT = 2
    STONE = 4
    MATURE = 3
    STAGE_1 = 5
    STAGE_2 = 6
    STAGE_3 = 7
    SCARECROW = 8
    FENCE = 9


class GameState(Enum):
    MAIN_MENU = 0
    GAME = 1
    SHOP = 2
    BUILD_MENU = 3
    PAUSE_MENU = 4

class PlantStage(Enum):
    NONE = -1
    STAGE_1 = 0
    STAGE_2 = 300
    STAGE_3 = 600
    MATURE = 1200

class WeatherType(Enum):
    STANDARD = "standard"
    RAIN = "rain"
    DROUGHT = "drought"


class ResourceType(str, Enum):
    WOOD = "wood"
    SEEDS = "seeds"
    COINS = "coins"
    HOE = "hoe"
    HUMMER = "hummer"
    FENCE = "fence"
    SCARECROW = "scarecrow"

class MainMenuAction(Enum):
    NONE = 0
    START_NEW_GAME = 1
    LOAD_EXISTING_GAME = 2
    QUIT_APPLICATION = 3
    TOGGLE_MUSIC = 4


class PauseMenuAction(Enum):
    NONE = 0
    RESUME = 1
    SAVE_GAME = 2
    QUIT_TO_MAIN_MENU = 3
    TOGGLE_MUSIC = 4
