"""Основной класс игры."""
import pygame

from game.core import (
    GameState, FPS,
    FOREST_SPREAD_INTERVAL, FOREST_SPREAD_CHANCE, RANDOM_TREE_CHANCE,
    SOUND_DIR, BGMUSIC_FILE, BGMUSIC_VOLUME,
)
from game.config.config import init_from_display
from game.config import config as game_config
from game.config.display import get_display_config
from game.world import World
from game.entities import Player
from game.ui import Renderer, CraftMenu, ShopMenu
from game.config.input_handler import InputHandler
from game.config.display import get_display_config
from game.core import EventManager
from game.entities.npc.merchant import Merchant



class Game:
    """
    Основной класс игры, управляющий циклом и состояниями.

    Composition Root — место сборки всех зависимостей.
    """

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        # Рассчитать размеры экрана
        display_config = get_display_config()
        init_from_display(display_config)

        self.screen = pygame.display.set_mode((game_config.WIDTH, game_config.HEIGHT))
        pygame.display.set_caption("Sberma Farm")
        self.clock = pygame.time.Clock()

        self._load_music()

        # Игровые объекты
        self.world = World()
        self.player = Player(5, 5)
        self.renderer = Renderer(self.screen)
        self.craft_menu = CraftMenu(self.screen)
        self.shop_menu = ShopMenu(self.screen)
        self.event_manager = EventManager()

        self.merchant = Merchant(8, 5, self.world)

        # Обработчик ввода (использует интерфейсы)
        self.input_handler = InputHandler(
            player=self.player,
            world=self.world,
            craft_menu=self.craft_menu,
            shop_menu=self.shop_menu,
            on_state_change=self._set_state,
            event_manager=self.event_manager,
            npc=self.merchant,
        )

        # Состояние
        self.state = GameState.GAME
        self.running = True
        self.tick = 0

    def _load_music(self) -> None:
        """Загрузить фоновую музыку."""
        try:
            pygame.mixer.music.load(f"{SOUND_DIR}/{BGMUSIC_FILE}")
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(BGMUSIC_VOLUME)
        except pygame.error as e:
            print(f"Не удалось загрузить музыку: {e}")

    def _set_state(self, state: GameState) -> None:
        """Установить состояние игры."""
        self.state = state

    def run(self) -> None:
        """Запустить игровой цикл."""
        while self.running:
            self.clock.tick(FPS)
            self.tick += 1

            self._handle_events()
            self._update()
            self._draw()

            pygame.display.flip()

        pygame.quit()

    def _handle_events(self) -> None:
        """Обработка событий."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            self.input_handler.handle_event(event, self.state)

    def _update(self) -> None:
        """Обновление игрового мира."""
        self.world.update_plants()

        if self.tick % FOREST_SPREAD_INTERVAL == 0:
            self.world.spread_forest(FOREST_SPREAD_CHANCE)

        self.world.random_spawn(RANDOM_TREE_CHANCE)
        self.merchant.update()
        self.event_manager.clear_old()

    def _draw(self) -> None:
        """Отрисовка."""
        self.renderer.draw_world(self.world)
        self.renderer.draw_player(self.player)
        self.renderer.draw_hud(self.player)
        self.renderer.draw_events(self.event_manager)
        self.renderer.draw_npc(self.merchant)

        if self.state == GameState.CRAFT:
            self.craft_menu.draw(self.player)
        elif self.state == GameState.SHOP:
            self.shop_menu.draw(self.player)
