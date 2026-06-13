from typing import Tuple
import pygame

from game.config import (
    CELL, SCREEN_HEIGHT_CELLS,
    COLORS,
    HUD_PADDING, HUD_BG_COLOR,
    EVENT_PADDING, EVENT_LINE_HEIGHT, EVENT_MARGIN,
    EventManager,
)
from game.ui.camera import Camera
from game.ui.renderers.textures import TextureManager
from game.core.interfaces import IPlayer
from game.entities.npc import Merchant, PestBird


class PlayerRenderer:
    """
    Отрисовка игрока
    """

    def __init__(self, screen: pygame.Surface, texture_manager: TextureManager):
        self.screen: pygame.Surface = screen
        self.textures: TextureManager = texture_manager

    def draw(self, player: IPlayer, camera: Camera) -> None:
        character = self.textures.get('character')
        if character:
            self.screen.blit(character, camera.apply(player.x, player.y))

class NPCRenderer:
    """
    Отрисовка NPS
    """

    def __init__(self, screen: pygame.Surface, texture_manager: TextureManager):
        self.screen: pygame.Surface = screen
        self.textures: TextureManager = texture_manager

    def draw(self, npc, camera: Camera) -> None:
        if isinstance(npc, Merchant):
            key = "merchant_sleep" if npc.fsm.current_state_name == "sleep" else "merchant"
        elif isinstance(npc, PestBird):
            key = "bird"
        else:
            return

        texture = self.textures.get(key)
        if texture:
            self.screen.blit(texture, camera.apply(npc.x, npc.y))

class HUDRenderer:
    """
    Отрисовка HUD 
    """

    def __init__(self, screen: pygame.Surface):
        self.screen: pygame.Surface = screen
        self.font: pygame.font.Font = pygame.font.SysFont(None, 24)

    def draw_hud(self, player: IPlayer, fps: float) -> None:
        """
        Отрисовать HUD
        """
        # Инвентарь
        text = f"{player.storage.get_inventory_str()}"
        text_surf = self.font.render(text, True, COLORS['TEXT'])

        pygame.draw.rect(
            self.screen, HUD_BG_COLOR,
            (HUD_PADDING, HUD_PADDING,
             text_surf.get_width() + 2 * HUD_PADDING,
             text_surf.get_height() + 2 * HUD_PADDING)
        )
        self.screen.blit(text_surf, (2 * HUD_PADDING, 2 * HUD_PADDING))

        # ФПС
        fps_text = f"FPS: {int(fps)}"
        fps_surf = self.font.render(fps_text, True, COLORS['TEXT'])
        fps_x = self.screen.get_width() - fps_surf.get_width() - 2 * HUD_PADDING
        fps_y = HUD_PADDING

        pygame.draw.rect(
            self.screen, HUD_BG_COLOR,
            (fps_x - HUD_PADDING, fps_y,
            fps_surf.get_width() + 2 * HUD_PADDING,
            fps_surf.get_height() + 2 * HUD_PADDING),
        )
        self.screen.blit(fps_surf, (fps_x, fps_y))

    def draw_events(self, event_manager: EventManager) -> None:
        events = event_manager.get_active()
        event_font = self.font

        event_type_colors = {
            "success": COLORS['EVENT_SUCCESS'],
            "error": COLORS['EVENT_ERROR'],
            "info": COLORS['EVENT_INFO'],
        }

        # события рисуются снизу вверх 
        for i, event in enumerate(reversed(events)):
            color: Tuple[int, int, int] = event_type_colors.get(
                event.event_type, COLORS['TEXT']
            )

            # Текст события
            text_surf: pygame.Surface = event_font.render(event.message, True, color)

            # Фон
            y_offset: int = i * EVENT_LINE_HEIGHT + EVENT_MARGIN
            rect_x: int = EVENT_PADDING
            rect_y: int = SCREEN_HEIGHT_CELLS*CELL - text_surf.get_height() - 2 * EVENT_PADDING - y_offset

            pygame.draw.rect(
                self.screen, (0, 0, 0),
                (rect_x, rect_y, text_surf.get_width() + 2 * EVENT_PADDING,
                 text_surf.get_height() + 2 * EVENT_PADDING)
            )

            self.screen.blit(text_surf, (rect_x + EVENT_PADDING, rect_y + EVENT_PADDING))
