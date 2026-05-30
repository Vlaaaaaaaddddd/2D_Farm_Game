"""Конфигурация: настройки, рецепты, привязки клавиш."""
from game.config.settings import *
from game.config.recipes import *
from game.config.keybinds import *

__all__ = [
    # Settings
    "SCREEN_WIDTH_CELLS"
    "SCREEN_HEIGHT_CELLS"
    "WORLD_WIDTH_CELLS" 
    "WORLD_HEIGHT_CELLS"
    "CELL",
    "FPS",
    "GROWTH_TIME",
    "STAGE_2_AGE",
    "STAGE_3_AGE",
    "MERCHANT_SLEEP_MIN",
    "MERCHANT_SLEEP_MAX",
    "MERCHANT_MOVE_INTERVAL",
    "TREE_SPAWN_CHANCE",
    "STONE_SPAWN_CHANCE",
    "RANDOM_TREE_CHANCE",
    "FOREST_SPREAD_CHANCE",
    "FOREST_SPREAD_INTERVAL",
    "FOREST_SPREAD_RANGE",
    "SEED_DROP_CHANCE",
    "PLAYER_SPAWN",
    "MERCHANT_SPAWN",
    "BIRD_SPAWN",
    "WEATHER_CHANGE_INTERVAL",
    # Recipes
    "CraftRecipe",
    "ShopItem",
    "BuildRecipe",
    "PlantRecipe",
    "SHOP_ITEMS",
    "BUILD_RECIPES",
    "PLANT_RECIPES",
    # Keybinds
    "GAME_KEYBINDS",
    "TOGGLE_STATE_KEY",
    # Config
    "WIDTH", 
    "HEIGHT",
]
