"""Рендерер игрока и HUD."""
from __future__ import annotations
import pygame

from game.core.enums import COLORS, CELL, WIDTH, HEIGHT
from game.ui.renderers.textures import TextureManager
from game.core.interfaces import IPlayer
from game.core.events import EventManager


class PlayerRenderer:
    """
    Отрисовка игрока.
    
    Отвечает ТОЛЬКО за рендеринг игрока.
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.textures = TextureManager()

    def draw(self, player: IPlayer) -> None:
        """
        Отрисовать игрока.
        
        Args:
            player: Объект игрока для отрисовки
        """
        rect = pygame.Rect(player.x * CELL, player.y * CELL, CELL, CELL)
        character = self.textures.get('character')
        if character:
            self.screen.blit(character, rect)

        # Индикатор мотыги
        if player.has_hoe:
            center = (player.x * CELL + CELL // 2, player.y * CELL + CELL // 2)
            pygame.draw.circle(self.screen, (0, 0, 0), center, 5)


class HUDRenderer:
    """
    Отрисовка HUD (интерфейса).
    
    Отвечает ТОЛЬКО за рендеринг HUD и событий.
    """

    # Константы отрисовки HUD
    HUD_PADDING = 5
    HUD_BG_COLOR = (0, 0, 0)

    # Цвета типов событий
    EVENT_COLORS = {
        "success": (100, 255, 100),  # Зелёный
        "error": (255, 100, 100),    # Красный
        "info": (255, 255, 100),     # Жёлтый
    }

    # Константы отрисовки событий
    EVENT_PADDING = 5
    EVENT_LINE_HEIGHT = 25
    EVENT_MARGIN = 10

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 24)

    def draw_hud(self, player: IPlayer) -> None:
        """
        Отрисовать HUD.
        
        Args:
            player: Объект игрока для отображения инвентаря
        """
        text = f"{player.storage.get_inventory_str()} | TAB - меню"
        text_surf = self.font.render(text, True, COLORS['TEXT'])

        # Фон
        pygame.draw.rect(
            self.screen, self.HUD_BG_COLOR,
            (self.HUD_PADDING, self.HUD_PADDING,
             text_surf.get_width() + 2 * self.HUD_PADDING,
             text_surf.get_height() + 2 * self.HUD_PADDING)
        )
        self.screen.blit(text_surf, (2 * self.HUD_PADDING, 2 * self.HUD_PADDING))

    def draw_events(self, event_manager: EventManager) -> None:
        """
        Отрисовать активные события.
        
        Args:
            event_manager: Менеджер событий для отображения
        """
        events = event_manager.get_active()
        event_font = self.font

        # Рисуем события снизу вверх
        for i, event in enumerate(reversed(events)):
            color = self.EVENT_COLORS.get(event.event_type, (255, 255, 255))

            # Текст события
            text_surf = event_font.render(event.message, True, color)

            # Фон
            y_offset = i * self.EVENT_LINE_HEIGHT + self.EVENT_MARGIN
            rect_x = self.EVENT_PADDING
            rect_y = HEIGHT - text_surf.get_height() - 2 * self.EVENT_PADDING - y_offset

            pygame.draw.rect(
                self.screen, (0, 0, 0),
                (rect_x, rect_y, text_surf.get_width() + 2 * self.EVENT_PADDING,
                 text_surf.get_height() + 2 * self.EVENT_PADDING)
            )

            self.screen.blit(text_surf, (rect_x + self.EVENT_PADDING, rect_y + self.EVENT_PADDING))
