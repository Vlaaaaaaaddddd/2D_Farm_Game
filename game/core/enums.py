"""Перечисления игры"""
from enum import Enum


class CellType(Enum):
    """Типы клеток игрового мира"""
    EMPTY = 0
    TREE = 1
    FARM_PLOT = 2
    PLANTED = 3
    STONE = 4
    STAGE_1 = 5
    STAGE_2 = 6
    STAGE_3 = 7
    MATURE = 10
    SCARECROW = 8
    FENCE = 9


class GameState(Enum):
    """Состояния игры"""
    GAME = 0
    SHOP = 1
    BUILD_MENU = 2


class PlantStage(Enum):
    """Стадии роста растения"""
    NONE = -1
    STAGE_1 = 0
    STAGE_2 = 300
    STAGE_3 = 600
    MATURE = 1200

class WeatherType(Enum):
    """Типы погоды"""
    STANDARD = "standard"
    RAIN = "rain"
    DROUGHT = "drought"


class ResourceType(str, Enum):
    """
    Типы ресурсов

    Использование:

        if resource == ResourceType.WOOD:
            storage.add(ResourceType.SEEDS, 5)
    """
    WOOD = "wood"
    SEEDS = "seeds"
    COINS = "coins"
    HOE = "hoe"
    HUMMER = "hummer"
    FENCE = "fence"
    SCARECROW = "scarecrow"

