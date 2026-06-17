"""Базовый класс меню."""
import pygame

from game.config import (
    SCREEN_WIDTH_CELLS, SCREEN_HEIGHT_CELLS, CELL,
    COLORS,
    MENU_BORDER_WIDTH, MENU_TITLE_Y_OFFSET, MENU_HINT_Y_OFFSET,
    MENU_HINT_X_OFFSET, MENU_ITEM_X_OFFSET, MENU_ITEM_Y_OFFSET, MENU_ITEM_Y_START,
)


class BaseMenu:
    """
    Базовый класс для всех меню
    """

    def __init__(
        self,
        screen: pygame.Surface,
        width: int,
        height: int,
        title: str,
        sound_manager,
    ):
        self.screen: pygame.Surface = screen
        self.width: int = width
        self.height: int = height
        self.title: str = title
        self.sound_manager = sound_manager
        self.selected_index: int = 0
        self.x: int = (SCREEN_WIDTH_CELLS*CELL - width) // 2
        self.y: int = (SCREEN_HEIGHT_CELLS*CELL - height) // 2

        # Шрифты
        self.title_font: pygame.font.Font = pygame.font.SysFont(None, 40)
        self.menu_font: pygame.font.Font = pygame.font.SysFont(None, 30)
        self.hint_font: pygame.font.Font = pygame.font.SysFont(None, 20)

    def move_selection(self, delta: int, count: int) -> None:
        """Переместить выделение"""
        self.selected_index = (self.selected_index + delta) % count
        self.sound_manager.play("choose")

    def _draw_overlay(self) -> None:
        """Затенение фона"""
        overlay: pygame.Surface = pygame.Surface((SCREEN_WIDTH_CELLS*CELL, SCREEN_HEIGHT_CELLS*CELL))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

    def _draw_window(self) -> None:
        """Отрисовка окна меню"""
        pygame.draw.rect(
            self.screen, COLORS['MENU_BG'],
            (self.x, self.y, self.width, self.height)
        )
        pygame.draw.rect(
            self.screen, COLORS['MENU_BORDER'],
            (self.x, self.y, self.width, self.height), MENU_BORDER_WIDTH
        )

        # Заголовок
        title_surf: pygame.Surface = self.title_font.render(self.title, True, COLORS['TEXT'])
        title_x: int = self.x + (self.width - title_surf.get_width()) // 2
        self.screen.blit(title_surf, (title_x, self.y + MENU_TITLE_Y_OFFSET))

    def _draw_hint(self, text: str) -> None:
        """Отрисовка подсказки"""
        hint: pygame.Surface = self.hint_font.render(text, True, (150, 150, 150))
        self.screen.blit(hint, (self.x + MENU_HINT_X_OFFSET, self.y + self.height - MENU_HINT_Y_OFFSET))
