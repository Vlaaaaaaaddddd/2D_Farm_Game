"""Настройки и баланс игры."""

# === ВИДЕО ===
WIDTH_CELLS = 15
HEIGHT_CELLS = 8
FPS = 60

# === БАЛАНС ИГРЫ ===
# Рост растений
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

#Player
PLAYER_SPAWN = (5,5)

# Торгаш
MERCHANT_SPAWN = (8,5)
MERCHANT_SLEEP_MIN = 2
MERCHANT_SLEEP_MAX = 3
MERCHANT_MOVE_INTERVAL = 60

# Птица 
BIRD_SPAWN = (0, 0)
BIRD_MOVE_INTERVAL = 30
BIRD_PROTECTION_RADIUS = 1 #радиус от игрока, на котором птица не нападает на грядки 

# Генерация мира
TREE_SPAWN_CHANCE = 0.1
STONE_SPAWN_CHANCE = 0.2
RANDOM_TREE_CHANCE = 0.00015

# Распространение леса
FOREST_SPREAD_CHANCE = 0.003
FOREST_SPREAD_INTERVAL = 480
FOREST_SPREAD_RANGE = 2

# Шансы действий
SEED_DROP_CHANCE = 0.5

#Расстояния 
SPAWN_SAFE_RADIUS = 1
PLAYER_NEARBY_DISTANCE = 1

# Погода 
from game.core.enums import WeatherType
WEATHER_CHANGE_INTERVAL = 1200 #Как часто меняется 
WEATHER_MODIFIERS = { # Какой модификатор применяется к каждому типу погоды
    WeatherType.STANDARD: 1.0,
    WeatherType.RAIN: 2.0,
    WeatherType.DROUGHT: 0.5,
}
WEATHER_SPEED_MODIFIERS = {
    WeatherType.STANDARD: 1.0,
    WeatherType.RAIN: 0.5, 
    WeatherType.DROUGHT: 2.0, 
}

WEATHER_TRANSITIONS = { #Матрица переходоов Маркова
    WeatherType.STANDARD: (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT], 
        [0.50, 0.35, 0.15]
        # [0.01, 0.01, 0.98]
    ),
    WeatherType.RAIN: (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT], 
        [0.40, 0.50, 0.10]
    ),
    WeatherType.DROUGHT: (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT], 
        [0.20, 0.10, 0.70]
    ),
}
