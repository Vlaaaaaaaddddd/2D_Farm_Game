import os

# Размеры окна
SCREEN_WIDTH_CELLS = 11
SCREEN_HEIGHT_CELLS = 7

# Управление
INPUT_REPEAT_DELAY = 250     # Задержка перед началом повтора
INPUT_REPEAT_INTERVAL = 80   # Интервал между повторами
# Меню
MENU_BORDER_WIDTH = 3
MENU_TITLE_Y_OFFSET = 40
MENU_HINT_Y_OFFSET = 30
MENU_HINT_X_OFFSET = 80
MENU_ITEM_X_OFFSET = 40
MENU_ITEM_Y_OFFSET = 40
MENU_ITEM_Y_START = 80
SHOP_BALANCE_Y_OFFSET = 10
SHOP_ITEM_Y_START = 120
TAB_LINE_Y_OFFSET = 77
MINI_MENUS_WIDTH = 480
MINI_MENUS_HIGHT= 400

# HUD
HUD_PADDING = 5
HUD_BG_COLOR = (0, 0, 0)

# События
EVENT_PADDING = 5
EVENT_LINE_HEIGHT = 25
EVENT_MARGIN = 10

# Камера 
CAMERA_DEADZONE_X = 1
CAMERA_DEADZONE_Y = 1

# Цвета
COLORS = {
    'BG': (21, 120, 0),
    'TEXT': (255, 255, 255),
    'MENU_BG': (50, 50, 50),
    'MENU_BORDER': (255, 255, 255),
    'SELECTION': (255, 255, 0),
    'ERROR': (255, 100, 100),
    'INACTIVE': (200, 200, 200),
    'BALANCE': (255, 215, 0),
    'EVENT_SUCCESS': (100, 255, 100),
    'EVENT_ERROR': (255, 100, 100),
    'EVENT_INFO': (255, 255, 100),
    'WEATHER_RAIN_OVERLAY': (43, 0, 255, 50),
    'WEATHER_RAIN_DROP': (48, 79, 255),
    'WEATHER_DROUGHT_OVERLAY': (255, 179, 0, 50), 
    'WEATHER_DROUGHT_CRACK': (60, 40, 20),
}

# Константы 
MAX_PREGEN_DEPTH = 12
MAX_PREGEN_ROOTS = 25
# L-система трещин засухи
CRACK_LSYSTEM_AXIOM = "F"
CRACK_LSYSTEM_EXPAND_ITERATIONS = 6

# АССЕТЫ
ASSETS_DIR = "game/assets/images"
SOUND_DIR = "game/assets/sounds"
BGMUSIC_FILE = "background.mp3"
BGMUSIC_VOLUME = 0.5

SFX_VOLUME = 0.7

SFX_MAPPING = {
    "chop": os.path.join(SOUND_DIR, "chop.wav"),
    "seed": os.path.join(SOUND_DIR, "seed.wav"),
    "build": os.path.join(SOUND_DIR, "build.wav"),
    "destroy": os.path.join(SOUND_DIR, "destroy.wav"),
    "attack": os.path.join(SOUND_DIR, "attack.wav"),
    "choose": os.path.join(SOUND_DIR, "choose.wav"),
    "error": os.path.join(SOUND_DIR, "error.wav"),
}

COMMAND_SFX = {
    "place_building": "build",
    "destroy_building": "destroy",
    "plant_seed": "seed",
    "action_primary": "chop",
}

# ТЕКСТУРЫ
TEXTURE_FILES = {
    'character': 'character_front.png',
    'grass': 'grass.png',
    'farm_plot': 'farm_plot.png',
    'tree': 'tree.png',
    'stone': 'stone.png',
    'stage1': 'stage1.png',
    'stage2': 'stage2.png',
    'stage3': 'stage3.png',
    'mature': 'mature.png',
    'merchant': 'merchant.png',
    'merchant_sleep': 'merchant_sleep.png',
    'bird': 'bird.png',
    'scarecrow': 'scarecrow.png',
    
}

INTRO_SLIDES = [
    os.path.join(ASSETS_DIR, "story_1.jpg"),
    os.path.join(ASSETS_DIR, "story_2.jpg")
]
