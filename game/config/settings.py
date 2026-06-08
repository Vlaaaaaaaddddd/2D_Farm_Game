"""Настройки и баланс игры."""

# ВИДЕО
# Размеры окна
SCREEN_WIDTH_CELLS = 15  
SCREEN_HEIGHT_CELLS = 8

# Размеры мира
WORLD_WIDTH_CELLS = 50   
WORLD_HEIGHT_CELLS = 50

CELL = 128
FPS = 60

# ГЕНЕРАЦИЯ МИРА
NOISE_SCALE = 4.0          # Чем больше число, тем мельче острова
NOISE_OCTAVES = 4          # Количество слоев детализации
NOISE_PERSISTENCE = 0.8    # Влияние мелких деталей 
NOISE_LACUNARITY = 5.0     # Изменение частоты мелких деталей

THRESHOLD_STONE = 0.25
THRESHOLD_TREE = 0.2
RANDOM_TREE_CHANCE = 0.0015 

# БАЛАНС ИГРЫ 
# Рост растений
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

#Player
PLAYER_SPAWN = (25, 25)

# Торгаш
MERCHANT_SPAWN = (30, 30)
MERCHANT_SLEEP_MIN = 2
MERCHANT_SLEEP_MAX = 3
MERCHANT_MOVE_INTERVAL = 60

# Птица 
BIRD_SPAWN = (10, 10)
BIRD_MOVE_INTERVAL = 15
BIRD_PROTECTION_RADIUS = 1 #радиус от игрока, на котором птица не нападает на грядки 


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
from game.config.enums import WeatherType
WEATHER_CHANGE_INTERVAL = 500 #Как часто меняется 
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

# (Вчера, сегодня) -> Вероятность погоды завтра 

    (WeatherType.STANDARD, WeatherType.STANDARD): (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.40, 0.35, 0.20]
    ),
    (WeatherType.RAIN, WeatherType.STANDARD): (  
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.65, 0.15, 0.20] 
    ),
    (WeatherType.DROUGHT, WeatherType.STANDARD): (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.20, 0.40, 0.40]
    ),


    (WeatherType.STANDARD, WeatherType.RAIN): (
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.35, 0.55, 0.10]
    ),
    (WeatherType.RAIN, WeatherType.RAIN): ( 
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.65, 0.25, 0.10] 
    ),
    (WeatherType.DROUGHT, WeatherType.RAIN): ( 
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.50, 0.40, 0.10]
    ),


    (WeatherType.STANDARD, WeatherType.DROUGHT): ( 
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.20, 0.10, 0.70]
    ),
    (WeatherType.DROUGHT, WeatherType.DROUGHT): ( 
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.45, 0.10, 0.45] 
    ),
    (WeatherType.RAIN, WeatherType.DROUGHT): ( 
        [WeatherType.STANDARD, WeatherType.RAIN, WeatherType.DROUGHT],
        [0.50, 0.10, 0.40]
    ),
}
