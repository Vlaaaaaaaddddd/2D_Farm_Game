"""Настройки и баланс игры."""

# === ВИДЕО ===
WIDTH_CELLS = 30
HEIGHT_CELLS = 16
FPS = 60

# === БАЛАНС ИГРЫ ===
# Рост растений
GROWTH_TIME = 1200
STAGE_2_AGE = 300
STAGE_3_AGE = 600

#Player
PLAYER_SPAWN = (10,10)

# Торгаш
MERCHANT_SPAWN = (8,10)
MERCHANT_SLEEP_MIN = 300
MERCHANT_SLEEP_MAX = 1000
MERCHANT_MOVE_INTERVAL = 60

# Птица 
BIRD_SPAWN = (0, 0)
BIRD_MOVE_INTERVAL = 30
BIRD_PROTECTION_RADIUS = 5 #радиус от игрока, на котором птица не нападает на грядки 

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
