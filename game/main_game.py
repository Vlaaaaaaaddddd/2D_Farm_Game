"""Основной класс игры."""
import pygame

from game.bootstrap import build_game_session
from game.config import (
    BGMUSIC_FILE,
    BGMUSIC_VOLUME,
    FOREST_SPREAD_CHANCE,
    FOREST_SPREAD_INTERVAL,
    FPS,
    GameState,
    RANDOM_TREE_CHANCE,
    SOUND_DIR,
    WEATHER_CHANGE_INTERVAL,
    CELL,
    SCREEN_HEIGHT_CELLS,
    SCREEN_WIDTH_CELLS,
)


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

        session = build_game_session(self.screen, on_state_change=self._set_state)
        self.world = session.world
        self.player = session.player
        self.renderer = session.renderer
        self.merchant_menu = session.merchant_menu
        self.build_menu = session.build_menu
        self.event_manager = session.event_manager
        self.weather = session.weather
        self.merchant = session.merchant
        self.pest_bird = session.pest_bird
        self.npcs = session.npcs
        self.input_handler = session.input_handler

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
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            self.input_handler.handle_event(event, self.state)

    def _update(self) -> None:
        self.event_manager.clear_old()

        if self.state != GameState.GAME:
            return

        if self.tick > 0 and self.tick % WEATHER_CHANGE_INTERVAL == 0:
            self.weather.update()

        self.world.update_plants(self.weather.growth_modifier)

        if self.tick > 0 and self.tick % FOREST_SPREAD_INTERVAL == 0:
            self.world.spread_forest(FOREST_SPREAD_CHANCE)

        self.world.random_spawn(RANDOM_TREE_CHANCE)
        self.merchant.update()
        self.pest_bird.update()

    def _draw(self) -> None:
        self.renderer.render_frame(
            world=self.world,
            player=self.player,
            npcs=self.npcs,
            weather=self.weather,
            event_manager=self.event_manager,
            state=self.state,
            merchant_menu=self.merchant_menu,
            build_menu=self.build_menu,
        )
