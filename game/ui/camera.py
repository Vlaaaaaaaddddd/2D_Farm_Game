import pygame
from game.config.settings import (
    CELL, 
    SCREEN_WIDTH_CELLS, SCREEN_HEIGHT_CELLS, 
    WORLD_WIDTH_CELLS, WORLD_HEIGHT_CELLS
)
from game.config import CAMERA_DEADZONE_X, CAMERA_DEADZONE_Y

class Camera:
    def __init__(self):
        self.width_px = WORLD_WIDTH_CELLS * CELL
        self.height_px = WORLD_HEIGHT_CELLS * CELL
        self.screen_w = SCREEN_WIDTH_CELLS * CELL
        self.screen_h = SCREEN_HEIGHT_CELLS * CELL
        
        # Смещение камеры в пикселях
        self.offset_x = 0
        self.offset_y = 0

        # Дедзон камеры
        self.margin_x = CAMERA_DEADZONE_X * CELL
        self.margin_y = CAMERA_DEADZONE_Y * CELL


        self.was_initialized = False

    def update(self, target_x_grid: int, target_y_grid: int) -> None:
        """Центрирует камеру на игроке"""
        # Переводим координаты клетки игрока в пиксели
        target_px_x = target_x_grid * CELL
        target_px_y = target_y_grid * CELL

        if not self.was_initialized:
            self.offset_x = target_px_x + CELL // 2 - self.screen_w // 2
            self.offset_y = target_px_y + CELL // 2 - self.screen_h // 2
            self.was_initialized = True

        # Игрок относительно экрана
        player_rel_x = target_px_x - self.offset_x
        player_rel_y = target_px_y - self.offset_y

        # Право/лево
        if player_rel_x > self.screen_w - self.margin_x - CELL:
            self.offset_x = target_px_x - (self.screen_w - self.margin_x - CELL)
        elif player_rel_x < self.margin_x:
            self.offset_x = target_px_x - self.margin_x

        # Верх/низ
        if player_rel_y > self.screen_h - self.margin_y - CELL:
            self.offset_y = target_px_y - (self.screen_h - self.margin_y - CELL)
        elif player_rel_y < self.margin_y:
            self.offset_y = target_px_y - self.margin_y

        self.offset_x = (self.offset_x // CELL) * CELL
        self.offset_y = (self.offset_y // CELL) * CELL

        # Защита от пустоты 
        max_x = self.width_px - self.screen_w
        max_y = self.height_px - self.screen_h
        self.offset_x = max(0, min(self.offset_x, max_x))
        self.offset_y = max(0, min(self.offset_y, max_y))

    def apply(self, x_grid: int, y_grid: int) -> pygame.Rect:
        """Квадрат камеры"""
        screen_x = x_grid * CELL - self.offset_x
        screen_y = y_grid * CELL - self.offset_y
        return pygame.Rect(screen_x, screen_y, CELL, CELL)