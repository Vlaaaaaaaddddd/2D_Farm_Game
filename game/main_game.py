import pygame

from game.bootstrap import build_game_session
from game.config import (
    BGMUSIC_FILE,
    BGMUSIC_VOLUME,
    FPS,
    CELL,
    SCREEN_HEIGHT_CELLS,
    SCREEN_WIDTH_CELLS,
    SOUND_DIR,
)
from game.game_loop import GameLoop
from game.core import FpsCounter


class Game:
    """Основной класс игры"""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH_CELLS * CELL, SCREEN_HEIGHT_CELLS * CELL)
        )
        pygame.display.set_caption("Sberma Farm")
        self.clock = pygame.time.Clock()

        self._load_music()

        self.loop = GameLoop(build_game_session(self.screen, on_state_change=self._set_state))
        session = self.loop.session
        self.world = session.world
        self.player = session.player
        self.renderer = session.renderer
        self.merchant_menu = session.merchant_menu
        self.build_menu = session.build_menu
        self.event_manager = session.event_manager
        self.weather = session.weather
        self.merchant_group = session.merchant_group
        self.pest_bird_flock = session.pest_bird_flock
        self.npcs = session.npcs
        self.input_handler = session.input_handler
        self.fps_counter = FpsCounter(maxlen=60)

    def _load_music(self) -> None:
        try:
            pygame.mixer.music.load(f"{SOUND_DIR}/{BGMUSIC_FILE}")
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(BGMUSIC_VOLUME)
        except pygame.error as e:
            print(f"Не удалось загрузить музыку: {e}")

    def _set_state(self, state) -> None:
        self.loop.set_state(state)

    def run(self) -> None:
        while self.loop.running:
            dt = self.clock.tick(FPS) / 1000.0  # Переводим в секунды
            self.fps_counter.update(dt)
            self._handle_events()
            self.loop.tick_frame(dt)
            self._draw()
            pygame.display.flip()

        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.loop.running = False
                return
            self.input_handler.handle_event(event, self.loop.state)

    def _draw(self) -> None:
        self.renderer.render_frame(
            world=self.world,
            player=self.player,
            npcs=self.npcs,
            weather=self.weather,
            event_manager=self.event_manager,
            state=self.loop.state,
            merchant_menu=self.merchant_menu,
            build_menu=self.build_menu,
            fps=self.fps_counter.fps,
        )
