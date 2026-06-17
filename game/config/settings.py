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
# Начальные ресурсы
STARTING_WOOD = 2
STARTING_SEEDS = 0
STARTING_COINS = 3
STARTING_TOOLS = {
    "hoe": False,
    "hummer": False,
}

# Рост растений
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

#Player
PLAYER_SPAWN = (25, 25)

# Торгаши
MERCHANT_SPAWNS = [
    (12, 12),
    (36, 12),
    (12, 36),
    (36, 36),
]
MERCHANT_SLEEP_MIN = 2
MERCHANT_SLEEP_MAX = 3
MERCHANT_MOVE_INTERVAL = 60

# Птицы-вредители
BIRD_SPAWNS = [
    (13, 13),
    (37, 13),
    (13, 37),
    (37, 37),
]
BIRD_SPAWN = BIRD_SPAWNS[0]  # первая точка
BIRD_MOVE_INTERVAL = 15
BIRD_PROTECTION_RADIUS = 1  # радиус, на котором птица не нападает на грядки

# Постройки
SCARECROW_PROTECTION_RADIUS = 2

# Boids птиц
BIRD_BOID_SEPARATION_RADIUS = 3.0
BIRD_BOID_PERCEPTION_RADIUS = 8.0
BIRD_BOID_WEIGHT_SEPARATION = 1.5
BIRD_BOID_WEIGHT_ALIGNMENT = 0.5
BIRD_BOID_WEIGHT_COHESION = 0.3
BIRD_BOID_TARGET_OFFSET_CLAMP = 5

# Boids торговцев
MERCHANT_BOID_SEPARATION_RADIUS = 5.0
MERCHANT_BOID_PERCEPTION_RADIUS = 12.0
MERCHANT_BOID_WEIGHT_SEPARATION = 2.0
MERCHANT_BOID_WEIGHT_ALIGNMENT = 0.0
MERCHANT_BOID_WEIGHT_COHESION = 0.0
MERCHANT_BOID_TARGET_OFFSET_CLAMP = 8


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
WEATHER_CHANGE_INTERVAL = 100 #Как часто меняется 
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
