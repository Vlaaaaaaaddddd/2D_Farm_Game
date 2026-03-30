"""Базовый класс меню."""
from __future__ import annotations
import pygame

from game.core.enums import COLORS, WIDTH, HEIGHT


class BaseMenu:
    """
    Базовый класс для всех меню.
    
    Отвечает за отрисовку окна меню и навигацию.
    """

    # Константы позиционирования
    WINDOW_BORDER_WIDTH = 3
    TITLE_Y_OFFSET = 20
    HINT_Y_OFFSET = 30
    HINT_X_OFFSET = 80
    ITEM_X_OFFSET = 40
    ITEM_Y_OFFSET = 40
    ITEM_Y_START = 80

    def __init__(self, screen: pygame.Surface, width: int, height: int, title: str):
        self.screen = screen
        self.width = width
        self.height = height
        self.title = title
        self.selected_index = 0
        self.x = (WIDTH - width) // 2
        self.y = (HEIGHT - height) // 2

        # Шрифты
        self.title_font = pygame.font.SysFont(None, 40)
        self.menu_font = pygame.font.SysFont(None, 30)
        self.hint_font = pygame.font.SysFont(None, 20)

    def move_selection(self, delta: int, count: int) -> None:
        """Переместить выделение."""
        self.selected_index = (self.selected_index + delta) % count

    def _draw_overlay(self) -> None:
        """Затенение фона."""
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

    def _draw_window(self) -> None:
        """Отрисовка окна меню."""
        pygame.draw.rect(self.screen, COLORS['MENU_BG'],
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(self.screen, COLORS['MENU_BORDER'],
                        (self.x, self.y, self.width, self.height), self.WINDOW_BORDER_WIDTH)

        # Заголовок
        title_surf = self.title_font.render(self.title, True, COLORS['TEXT'])
        title_x = self.x + (self.width - title_surf.get_width()) // 2
        self.screen.blit(title_surf, (title_x, self.y + self.TITLE_Y_OFFSET))

    def _draw_hint(self, text: str) -> None:
        """Отрисовка подсказки."""
        hint = self.hint_font.render(text, True, (150, 150, 150))
        self.screen.blit(hint, (self.x + self.HINT_X_OFFSET, self.y + self.height - self.HINT_Y_OFFSET))
