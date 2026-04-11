"""Рендерер игрока и HUD."""
from typing import Tuple
import pygame

from game.core import (
    COLORS, CELL, WIDTH, HEIGHT,
    HUD_PADDING, HUD_BG_COLOR,
    EVENT_PADDING, EVENT_LINE_HEIGHT, EVENT_MARGIN,
)
from game.ui.renderers.textures import TextureManager
from game.core.interfaces import IPlayer
from game.core.events import EventManager


class PlayerRenderer:
    """
    Отрисовка игрока.
    """

    def __init__(self, screen: pygame.Surface):
        self.screen: pygame.Surface = screen
        self.textures: TextureManager = TextureManager()

    def draw(self, player: IPlayer) -> None:
        """
        Отрисовать игрока.

        Args:
            player: Объект игрока для отрисовки
        """
        rect: pygame.Rect = pygame.Rect(player.x * CELL, player.y * CELL, CELL, CELL)
        character = self.textures.get('character')
        if character:
            self.screen.blit(character, rect)

        # Индикатор мотыги
        if player.has_hoe:
            center: Tuple[int, int] = (player.x * CELL + CELL // 2, player.y * CELL + CELL // 2)
            pygame.draw.circle(self.screen, (0, 0, 0), center, 5)

class NPCRenderer:
    """
    Отрисовка NPC.

    Отвечает за отображение NPC на экране по их позициям.
    """

    def __init__(self, screen: pygame.Surface):
        self.screen: pygame.Surface = screen
        self.textures: TextureManager = TextureManager()

    def draw(self, npc) -> None:
        """
        Отрисовать NPC.

        Args:
            npc: Объект NPC с атрибутами x и y
        """
        rect: pygame.Rect = pygame.Rect(npc.x * CELL, npc.y * CELL, CELL, CELL)

        # Определяем текстуру по состоянию FSM
        if hasattr(npc, 'fsm') and npc.fsm.current_state_name == "sleep":
            texture = self.textures.get('merchant_sleep')
        else:
            texture = self.textures.get('merchant')

        if texture:
            self.screen.blit(texture, rect)

class HUDRenderer:
    """
    Отрисовка HUD (интерфейса).
    """

    def __init__(self, screen: pygame.Surface):
        self.screen: pygame.Surface = screen
        self.font: pygame.font.Font = pygame.font.SysFont(None, 24)

    def draw_hud(self, player: IPlayer) -> None:
        """
        Отрисовать HUD.

        Args:
            player: Объект игрока для отображения инвентаря
        """
        text: str = f"{player.storage.get_inventory_str()} | TAB - меню"
        text_surf: pygame.Surface = self.font.render(text, True, COLORS['TEXT'])

        # Фон
        pygame.draw.rect(
            self.screen, HUD_BG_COLOR,
            (HUD_PADDING, HUD_PADDING,
             text_surf.get_width() + 2 * HUD_PADDING,
             text_surf.get_height() + 2 * HUD_PADDING)
        )
        self.screen.blit(text_surf, (2 * HUD_PADDING, 2 * HUD_PADDING))

    def draw_events(self, event_manager: EventManager) -> None:
        """
        Отрисовать активные события.

        Args:
            event_manager: Менеджер событий для отображения
        """
        events = event_manager.get_active()
        event_font = self.font

        # Маппинг типов событий к цветам
        event_type_colors = {
            "success": COLORS['EVENT_SUCCESS'],
            "error": COLORS['EVENT_ERROR'],
            "info": COLORS['EVENT_INFO'],
        }

        # Рисуем события снизу вверх
        for i, event in enumerate(reversed(events)):
            color: Tuple[int, int, int] = event_type_colors.get(
                event.event_type, COLORS['TEXT']
            )

            # Текст события
            text_surf: pygame.Surface = event_font.render(event.message, True, color)

            # Фон
            y_offset: int = i * EVENT_LINE_HEIGHT + EVENT_MARGIN
            rect_x: int = EVENT_PADDING
            rect_y: int = HEIGHT - text_surf.get_height() - 2 * EVENT_PADDING - y_offset

            pygame.draw.rect(
                self.screen, (0, 0, 0),
                (rect_x, rect_y, text_surf.get_width() + 2 * EVENT_PADDING,
                 text_surf.get_height() + 2 * EVENT_PADDING)
            )

            self.screen.blit(text_surf, (rect_x + EVENT_PADDING, rect_y + EVENT_PADDING))
