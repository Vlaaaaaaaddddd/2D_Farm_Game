"""Основной рендерер, объединяющий все компоненты."""
import pygame

from game.ui.renderers.textures import TextureManager
from game.ui.renderers.world import WorldRenderer
from game.ui.renderers.entities import PlayerRenderer, HUDRenderer, NPCRenderer
from game.core.interfaces import IWorld, IPlayer
from game.core.events import EventManager


class Renderer:
    """
    Фасад для всех рендереров.

    Предоставляет единый интерфейс для отрисовки всех компонентов.
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.texture_manager = TextureManager()
        self.world_renderer = WorldRenderer(screen, self.texture_manager)
        self.player_renderer = PlayerRenderer(screen, self.texture_manager)
        self.hud_renderer = HUDRenderer(screen)
        self.npc_renderer = NPCRenderer(screen, self.texture_manager)

    def draw_world(self, world: IWorld) -> None:
        """Отрисовать мир."""
        self.world_renderer.draw(world)

    def draw_player(self, player: IPlayer) -> None:
        """Отрисовать игрока."""
        self.player_renderer.draw(player)

    def draw_hud(self, player: IPlayer) -> None:
        """Отрисовать HUD."""
        self.hud_renderer.draw_hud(player)

    def draw_npc(self, npc) -> None:
        """Отрисовать NPC."""
        self.npc_renderer.draw(npc)

    def draw_events(self, event_manager: EventManager) -> None:
        """Отрисовать события."""
        self.hud_renderer.draw_events(event_manager)
