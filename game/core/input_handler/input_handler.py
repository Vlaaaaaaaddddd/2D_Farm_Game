from typing import Optional, Tuple
import pygame

from game.config import GameState, PauseMenuAction, GAME_KEYBINDS, TOGGLE_STATE_KEY, COMMAND_SFX
from game.entities import Player
from game.entities.npc import Merchant
from game.core.interfaces import IWorld, IEventManager, IStateHandler
from game.ui import MerchantMenu, BuildMenu, PauseMenu
from game.core.commands import (
    CommandRegistry,
    MoveCommand,
    ActionPrimaryCommand,
    PlaceBuildingCommand,
    DestroyBuildingCommand,
    PlantSeedCommand,
)


class InputHandler:
    """
    Обрабатывает все события ввода
    """

    def __init__(
        self,
        player: Player,
        world: IWorld,
        merchant_menu: MerchantMenu,
        build_menu: BuildMenu,
        pause_menu: PauseMenu,
        on_save,
        on_state_change: IStateHandler,
        on_toggle_music,
        intro_cutscene,
        event_manager: IEventManager,
        npcs: list,
        sound_manager,
    ):
        self.player = player
        self.world = world
        self.merchant_menu = merchant_menu
        self.build_menu = build_menu
        self.pause_menu = pause_menu
        self.on_save = on_save
        self.on_state_change = on_state_change
        self.on_toggle_music = on_toggle_music
        self.intro_cutscene = intro_cutscene
        self.event_manager = event_manager
        self.npcs = npcs or []
        self.sound_manager = sound_manager

        # Реестр команд
        self.registry = CommandRegistry()
        self._register_commands()
        
    def _register_commands(self) -> None:
        """Зарегистрировать все команды"""
        # Движение
        self.registry.register("move_left", lambda: MoveCommand(self.player, self.world, -1, 0, self.npcs))
        self.registry.register("move_right", lambda: MoveCommand(self.player, self.world, 1, 0, self.npcs))
        self.registry.register("move_up", lambda: MoveCommand(self.player, self.world, 0, -1, self.npcs))
        self.registry.register("move_down", lambda: MoveCommand(self.player, self.world, 0, 1, self.npcs))

        # Действия
        self.registry.register("place_building", lambda: PlaceBuildingCommand(self.player, self.world))
        self.registry.register("destroy_building", lambda: DestroyBuildingCommand(self.player, self.world))
        self.registry.register("plant_seed", lambda: PlantSeedCommand(self.player, self.world))
        self.registry.register("action_primary", lambda: ActionPrimaryCommand(self.player, self.world))

    def _add_event_from_result(self, result: Optional[Tuple[bool, str]]) -> None:
        """Добавить событие по результату действия"""
        if not isinstance(result, tuple) or len(result) < 2:
            return
        event_type = "success" if result[0] else "error"
        self.event_manager.add(result[1], event_type)

    def _play_result_sfx(
        self,
        result: Optional[Tuple[bool, str]],
        command_key: str | None = None,
    ) -> None:
        if not isinstance(result, tuple) or len(result) < 2:
            return
        if result[0]:
            sfx = COMMAND_SFX.get(command_key) if command_key else None
            if sfx:
                self.sound_manager.play(sfx)
        else:
            self.sound_manager.play("error")

    def _merchants(self) -> list[Merchant]:
        return [npc for npc in self.npcs if isinstance(npc, Merchant)]

    def handle_event(self, event: pygame.event.Event, state: GameState) -> None:
        """
        Обработать событие
        """

        if state == GameState.INTRO:
            self._handle_intro_input(event)
            return
        
        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_ESCAPE:
            if state == GameState.PAUSE_MENU:
                self.on_state_change(GameState.GAME)
            elif state in (GameState.SHOP, GameState.BUILD_MENU):
                self.on_state_change(GameState.GAME)
            elif state == GameState.GAME:
                self.on_state_change(GameState.PAUSE_MENU)
            return

        if event.key == TOGGLE_STATE_KEY:
            self._handle_tab(state)
        elif event.key == pygame.K_b:  
            if state == GameState.GAME:
                self.on_state_change(GameState.BUILD_MENU)
        elif state == GameState.GAME:
            self._handle_game_input(event)
        elif state == GameState.SHOP:
            self._handle_shop_input(event)
        elif state == GameState.BUILD_MENU:
            result = self.build_menu.handle_input(event, self.player)
            self._add_event_from_result(result)
            if result and result[0]: 
                self.on_state_change(GameState.GAME)
        elif state == GameState.PAUSE_MENU:
            action = self.pause_menu.handle_input(event)
            self._handle_pause_action(action)
            return

    def _handle_tab(self, state: GameState) -> None:
        """Открыть магазин у ближайшего торговца, если можно"""
        if state == GameState.SHOP:
            self.on_state_change(GameState.GAME)
            return

        if state != GameState.GAME:
            return

        merchants = self._merchants()
        if not merchants:
            return

        merchant = min(merchants, key=lambda m: m.distance_to(self.player))
        success, message = merchant.try_open_shop(self.player)
        result = (success, message)
        self._add_event_from_result(result)
        self._play_result_sfx(result)

        if success:
            self.on_state_change(GameState.SHOP)

    def _handle_game_input(self, event: pygame.event.Event) -> None:
        """
        Ввод в режиме игры
        """
        command_key = GAME_KEYBINDS.get(event.key)
        if command_key:
            result = self.registry.execute(command_key)
            self._add_event_from_result(result)
            self._play_result_sfx(result, command_key)


    def _handle_shop_input(self, event: pygame.event.Event) -> None:
        """Ввод в меню торговца"""
        result = self.merchant_menu.handle_input(event, self.player)
        self._add_event_from_result(result)

    def _handle_pause_action(self, action: PauseMenuAction) -> None:
        if action == PauseMenuAction.RESUME:
            self.on_state_change(GameState.GAME)
        elif action == PauseMenuAction.SAVE_GAME:
            self.on_save()
            self.on_state_change(GameState.GAME)
        elif action == PauseMenuAction.TOGGLE_MUSIC:
            self.on_toggle_music()
        elif action == PauseMenuAction.QUIT_TO_MAIN_MENU:
            self.on_state_change(GameState.MAIN_MENU)

    def _handle_intro_input(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if self.intro_cutscene:
                    is_finished = self.intro_cutscene.advance()
                    
                    if is_finished:
                        self.on_state_change(GameState.GAME)
