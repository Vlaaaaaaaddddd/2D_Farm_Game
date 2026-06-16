import pygame

from game.config import EventManager, GameState
from game.core.interfaces import IPlayer, IWorld
from game.ui.camera import Camera
from game.ui import BuildMenu, MerchantMenu, PauseMenu
from game.ui.renderers.entities import HUDRenderer, NPCRenderer, PlayerRenderer
from game.ui.renderers.textures import TextureManager
from game.ui.renderers.weather import WeatherRenderer
from game.ui.renderers.world import WorldRenderer


class Renderer:
    """Фасад для всех рендереров"""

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

    def draw_hud(self, player: IPlayer, fps: float) -> None:
        self.hud_renderer.draw_hud(player, fps)


    def draw_npc(self, npc) -> None:
        self.npc_renderer.draw(npc, self.camera)

    def draw_events(self, event_manager: EventManager) -> None:
        self.hud_renderer.draw_events(event_manager)

    def draw_weather(self, weather) -> None:
        self.weather_renderer.draw(weather)

    def render_frame(
        self,
        world: IWorld,
        player: IPlayer,
        npcs: list,
        weather,
        event_manager: EventManager,
        state: GameState,
        merchant_menu: MerchantMenu,
        build_menu: BuildMenu,
        pause_menu: PauseMenu,
        fps: float,
    ) -> None:
        """Отрисовать полный кадр"""
        self.update_camera(player)
        self.draw_world(world)
        self.draw_player(player)
        for npc in npcs:
            self.draw_npc(npc)
        self.draw_weather(weather)
        self.draw_hud(player, fps)
        self.draw_events(event_manager)

        if state == GameState.SHOP:
            merchant_menu.draw(player)
        elif state == GameState.BUILD_MENU:
            build_menu.draw(player)
        elif state == GameState.PAUSE_MENU:
            pause_menu.draw()
