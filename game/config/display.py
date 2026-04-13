"""Динамическая конфигурация дисплея."""
import pygame
from game.config.settings import WIDTH_CELLS, HEIGHT_CELLS


def get_display_config(
    width_cells: int = None,
    height_cells: int = None,
    max_cell_size: int = 64,
) -> dict:
    """
    Рассчитать размеры окна и клетки под текущий экран.

    Args:
        width_cells: Количество клеток по ширине (по умолчанию из enums)
        height_cells: Количество клеток по высоте (по умолчанию из enums)
        max_cell_size: Максимальный размер одной клетки (пиксели)

    Returns:
        Словарь с ключами: CELL, WIDTH, HEIGHT
    """
    if width_cells is None:
        width_cells = WIDTH_CELLS
    if height_cells is None:
        height_cells = HEIGHT_CELLS

    info = pygame.display.Info()
    screen_w = info.current_w
    screen_h = info.current_h

    if screen_w <= 0 or screen_h <= 0:
        screen_w = 1920
        screen_h = 1080

    # Вычитаем панель задач Windows (~48px снизу)
    # и отступы рамки окна
    screen_w -= 16
    screen_h -= 64

    cell_w = screen_w // width_cells
    cell_h = screen_h // height_cells
    cell = min(cell_w, cell_h, max_cell_size)
    cell = max(cell, 32)

    width = cell * width_cells
    height = cell * height_cells

    return {'CELL': cell, 'WIDTH': width, 'HEIGHT': height}
