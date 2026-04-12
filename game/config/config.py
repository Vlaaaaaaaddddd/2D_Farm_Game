'''Рантайм-конфигурация — обновляется при запуске'''
CELL = 64
WIDTH = 1024
HEIGHT = 576

def init_from_display(display_config: dict) -> None:
    """Обновить конфиг из результатов display.py."""
    global CELL, WIDTH, HEIGHT
    CELL = display_config['CELL']
    WIDTH = display_config['WIDTH']
    HEIGHT = display_config['HEIGHT']