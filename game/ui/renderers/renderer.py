import pygame
import random 

from game.ui.renderers.textures import TextureManager
from game.ui.renderers.world import WorldRenderer
from game.ui.renderers.entities import PlayerRenderer, HUDRenderer, NPCRenderer
from game.core.interfaces import IWorld, IPlayer
from game.core.events import EventManager
from game.ui.renderers.weather import WeatherRenderer
from game.ui.camera import Camera


class Renderer:
    """
    Фасад для всех рендереров
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.texture_manager = TextureManager()
        self.camera = Camera()
        self.world_renderer = WorldRenderer(screen, self.texture_manager)
        self.weather_renderer = WeatherRenderer(screen)
        self.player_renderer = PlayerRenderer(screen, self.texture_manager)
        self.hud_renderer = HUDRenderer(screen)
        self.npc_renderer = NPCRenderer(screen, self.texture_manager)

    def update_camera(self, player: IPlayer) -> None:
        self.camera.update(player.x, player.y)

    def draw_world(self, world: IWorld) -> None:
        self.world_renderer.draw(world, self.camera)

    def draw_player(self, player: IPlayer) -> None:
        self.player_renderer.draw(player, self.camera)

    def draw_hud(self, player: IPlayer) -> None:
        self.hud_renderer.draw_hud(player)

    def draw_npc(self, npc) -> None:
        self.npc_renderer.draw(npc, self.camera)

    def draw_events(self, event_manager: EventManager) -> None:
        self.hud_renderer.draw_events(event_manager)

    def draw_weather(self, weather) -> None:
        self.weather_renderer.draw(weather)

