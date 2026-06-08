"""Основной класс игры."""
import pygame

from game.config import (
    GameState, FPS, CELL, SCREEN_WIDTH_CELLS, SCREEN_HEIGHT_CELLS,
    FOREST_SPREAD_INTERVAL, FOREST_SPREAD_CHANCE, RANDOM_TREE_CHANCE,
    SOUND_DIR, BGMUSIC_FILE, BGMUSIC_VOLUME,
    EventManager, PLAYER_SPAWN, MERCHANT_SPAWN, BIRD_SPAWN, WEATHER_CHANGE_INTERVAL,
)
from game.core import WeatherSystem
from game.world import World
from game.entities import Player
from game.ui import Renderer, MerchantMenu, BuildMenu
from game.core.input_handler import InputHandler
from game.entities.npc.merchant import Merchant
from game.entities.npc.pest_bird import PestBird


class Game:
    """
    Основной класс игры, управляющий циклом и состояниями
    """

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH_CELLS * CELL, SCREEN_HEIGHT_CELLS * CELL)
        )
        pygame.display.set_caption("Sberma Farm")
        self.clock = pygame.time.Clock()

        self._load_music()

        # Игровые объекты
        self.world = World()
        
        self.player = Player(*PLAYER_SPAWN)
        self.world.threats.append(self.player)

        self.renderer = Renderer(self.screen)
        self.merchant_menu = MerchantMenu(self.screen)
        self.build_menu = BuildMenu(self.screen)
        self.event_manager = EventManager()

        self.weather = WeatherSystem(self.event_manager)

        self.merchant = Merchant(*MERCHANT_SPAWN, self.world, self.weather)
        self.pest_bird = PestBird(*BIRD_SPAWN, self.world, self.weather)
        self.npcs = [self.merchant, self.pest_bird]

        

        # Обработчик ввода (использует интерфейсы)
        self.input_handler = InputHandler(
            player=self.player,
            world=self.world,
            merchant_menu=self.merchant_menu,
            build_menu=self.build_menu,
            on_state_change=self._set_state,
            event_manager=self.event_manager,
            npcs=self.npcs,
        )

        # Состояние
        self.state = GameState.GAME
        self.running = True
        self.tick = 0

    def _load_music(self) -> None:
        try:
            pygame.mixer.music.load(f"{SOUND_DIR}/{BGMUSIC_FILE}")
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(BGMUSIC_VOLUME)
        except pygame.error as e:
            print(f"Не удалось загрузить музыку: {e}")

    def _set_state(self, state: GameState) -> None:
        self.state = state

    def run(self) -> None:
        while self.running:
            self.clock.tick(FPS)
            self.tick += 1

            self._handle_events()
            self._update()
            self._draw()

            pygame.display.flip()

        pygame.quit()

    def _handle_events(self) -> None:
        """Обработка событий"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            self.input_handler.handle_event(event, self.state)

    def _update(self) -> None:
        """Обновление игрового мира"""
        if self.tick % WEATHER_CHANGE_INTERVAL == 0:
            self.weather.update()

        self.world.update_plants(self.weather.growth_modifier)

        if self.tick % FOREST_SPREAD_INTERVAL == 0:
            self.world.spread_forest(FOREST_SPREAD_CHANCE)

        self.world.random_spawn(RANDOM_TREE_CHANCE)
        self.merchant.update()
        self.pest_bird.update()
        self.event_manager.clear_old()

    def _draw(self) -> None:
        self.renderer.update_camera(self.player)
        #Сначала рендерим мир
        self.renderer.draw_world(self.world)
        # Потом сущностейе
        self.renderer.draw_player(self.player)
        for npc in self.npcs:
            self.renderer.draw_npc(npc)

        # Потом погоду
        self.renderer.draw_weather(self.weather)

        # Затем интерфейс
        self.renderer.draw_hud(self.player)
        self.renderer.draw_events(self.event_manager)

        if self.state == GameState.SHOP:
            self.merchant_menu.draw(self.player)
        if self.state == GameState.BUILD_MENU:
            self.build_menu.draw(self.player)

