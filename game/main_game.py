import pygame

from game.bootstrap import build_game_session
from game.ui import MainMenu, PauseMenu, IntroCutscene
from game.config import (
    BGMUSIC_FILE,
    BGMUSIC_VOLUME,
    FPS,
    CELL,
    SCREEN_HEIGHT_CELLS,
    SCREEN_WIDTH_CELLS,
    SOUND_DIR,
    INPUT_REPEAT_DELAY,
    INPUT_REPEAT_INTERVAL,
    INTRO_SLIDES,
    GameState,
    MainMenuAction,
    Messages,
)
from game.game_loop import GameLoop
from game.core import FpsCounter, SoundManager
from game.save_system import SaveSystem


class Game:
    """Основной класс игры"""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH_CELLS * CELL, SCREEN_HEIGHT_CELLS * CELL)
        )
        pygame.display.set_caption("My Little Farm")
        self.clock = pygame.time.Clock()
        self.sound_manager = SoundManager()
        self._load_music()
        self.music_enabled = True
        
        self.main_menu = MainMenu(self.screen, sound_manager=self.sound_manager)
        self.pause_menu = PauseMenu(self.screen, sound_manager=self.sound_manager)

        self.intro_cutscene = IntroCutscene(self.screen, INTRO_SLIDES)

        self.loop = GameLoop()
        self.fps_counter = FpsCounter()

        self.loop.state = GameState.MAIN_MENU
        

        pygame.key.set_repeat(INPUT_REPEAT_DELAY, INPUT_REPEAT_INTERVAL)
        
    @property
    def session(self): return self.loop.session

    @property
    def world(self): return self.session.world

    @property
    def player(self): return self.session.player

    @property
    def renderer(self): return self.session.renderer

    @property
    def merchant_menu(self): return self.session.merchant_menu

    @property
    def build_menu(self): return self.session.build_menu

    @property
    def event_manager(self): return self.session.event_manager

    @property
    def weather(self): return self.session.weather

    @property
    def npcs(self): return self.session.npcs

    @property
    def input_handler(self): return self.session.input_handler


    def _load_music(self) -> None:
        try:
            pygame.mixer.music.load(f"{SOUND_DIR}/{BGMUSIC_FILE}")
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(BGMUSIC_VOLUME)
        except pygame.error as e:
            print(f"Не удалось загрузить музыку: {e}")
        
    def toggle_music(self) -> None:
        """Вкл/выкл музыки"""
        self.music_enabled = not self.music_enabled
        
        if self.music_enabled:
            pygame.mixer.music.unpause()
        else:
            pygame.mixer.music.pause()

        self.main_menu.set_music_text(self.music_enabled)
        self.pause_menu.set_music_text(self.music_enabled)

    def _set_state(self, state) -> None:
        self.loop.set_state(state)

    def save_game(self) -> None:
        session = self.loop.session
        if session is None:
            return
        SaveSystem.save_game(session)
        session.event_manager.add(Messages.GAME_SAVED, "success")

    def load_game(self) -> bool:
        if not SaveSystem.save_exists():
            session = self.loop.session
            if session is not None:
                session.event_manager.add(Messages.NO_SAVE_FILE, "error")
            return False

        try:
            save_data = SaveSystem.load_game()
            session = build_game_session(
                self.screen,
                on_state_change=self._set_state,
                pause_menu=self.pause_menu,
                on_save=self.save_game,
                on_toggle_music=self.toggle_music,
                sound_manager=self.sound_manager,
                save_data=save_data,
            )
            self.loop.set_session(session)
            session.event_manager.add(Messages.GAME_LOADED, "success")
            return True
        except Exception as e:
            session = self.loop.session
            if session is not None:
                session.event_manager.add(Messages.LOAD_FAILED.format(e), "error")
            return False
        
    def _setup_new_game_session(self) -> None:
        self.intro_cutscene.reset()
        session = build_game_session(
            self.screen,
            on_state_change=self._set_state,
            pause_menu=self.pause_menu,
            on_save=self.save_game,
            on_toggle_music=self.toggle_music,
            intro_cutscene=self.intro_cutscene,
            sound_manager=self.sound_manager,
        )
        self.loop.set_session(session)
        self._set_state(GameState.INTRO)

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

            if self.loop.state == GameState.MAIN_MENU:
                action = self.main_menu.handle_input(event)
                self._handle_menu_action(action)
            else:
                self.input_handler.handle_event(event, self.loop.state)
        
    def _handle_menu_action(self, action: MainMenuAction) -> None:
        if action == MainMenuAction.START_NEW_GAME:
            self._setup_new_game_session()
        elif action == MainMenuAction.LOAD_EXISTING_GAME:
            self._load_game_session()
        elif action == MainMenuAction.TOGGLE_MUSIC: 
            self.toggle_music()
        elif action == MainMenuAction.QUIT_APPLICATION:
            self._quit_game()

    def _load_game_session(self) -> None:
        if self.load_game():
            self._set_state(GameState.GAME)

    def _quit_game(self) -> None:
        self.loop.running = False

    def _draw(self) -> None:
        if self.loop.state == GameState.MAIN_MENU:
            self.main_menu.draw()
        elif self.loop.state == GameState.INTRO:
            self.intro_cutscene.draw()
        else:
            self.renderer.render_frame(
                world=self.world,
                player=self.player,
                npcs=self.npcs,
                weather=self.weather,
                event_manager=self.event_manager,
                state=self.loop.state,
                merchant_menu=self.merchant_menu,
                build_menu=self.build_menu,
                pause_menu=self.pause_menu,
                fps=self.fps_counter.fps,
            )
