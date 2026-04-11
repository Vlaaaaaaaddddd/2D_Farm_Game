"""Обработчик ввода игрока на основе команд."""
from typing import Callable, Optional, Tuple
import pygame

from game.core.enums import GameState
from game.entities import Player
from game.core.interfaces import IWorld, IEventManager, IStateHandler
from game.ui import CraftMenu, ShopMenu
from game.core.commands import (
    CommandRegistry,
    MoveCommand,
    ActionPrimaryCommand,
    DigPlotCommand,
    PlantSeedCommand,
)


class InputHandler:
    """
    Обрабатывает все события ввода через Command Pattern
    """

    def __init__(
        self,
        player: Player,
        world: IWorld,
        craft_menu: CraftMenu,
        shop_menu: ShopMenu,
        on_state_change: IStateHandler,
        event_manager: IEventManager,
        npc=None,
    ):
        self.player = player
        self.world = world
        self.craft_menu = craft_menu
        self.shop_menu = shop_menu
        self.on_state_change = on_state_change
        self.event_manager = event_manager
        self.npc = npc

        # Реестр команд
        self.registry = CommandRegistry()
        self._register_commands()
        
    def _register_commands(self) -> None:
        """Зарегистрировать все команды."""
        # Движение
        self.registry.register("move_left", lambda: MoveCommand(self.player, self.world, -1, 0, self.npc))
        self.registry.register("move_right", lambda: MoveCommand(self.player, self.world, 1, 0, self.npc))
        self.registry.register("move_up", lambda: MoveCommand(self.player, self.world, 0, -1, self.npc))
        self.registry.register("move_down", lambda: MoveCommand(self.player, self.world, 0, 1, self.npc))

        # Действия
        self.registry.register("dig_plot", lambda: DigPlotCommand(self.player, self.world))
        self.registry.register("plant_seed", lambda: PlantSeedCommand(self.player, self.world))
        self.registry.register("action_primary", lambda: ActionPrimaryCommand(self.player, self.world))

    def _add_event_from_result(self, result: Optional[Tuple[bool, str]]) -> None:
        """Добавить событие по результату действия."""
        if result:
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)

    def handle_event(self, event: pygame.event.Event, state: GameState) -> None:
        """
        Обработать событие.

        Args:
            event: Событие pygame
            state: Текущее состояние игры
        """
        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_TAB:
            self._handle_tab(state)
        elif state == GameState.GAME:
            self._handle_game_input(event)
        elif state == GameState.CRAFT:
            self._handle_craft_input(event)
        elif state == GameState.SHOP:
            self._handle_shop_input(event)

    def _handle_tab(self, state: GameState) -> None:
        """Переключение между состояниями."""
        if state == GameState.GAME:
            self.on_state_change(GameState.CRAFT)
        elif state == GameState.CRAFT:
            self.on_state_change(GameState.SHOP)
        elif state == GameState.SHOP:
            self.on_state_change(GameState.GAME)

    def _handle_game_input(self, event: pygame.event.Event) -> None:
        """
        Ввод в режиме игры.
        
        Использует реестр команд вместо прямых вызовов.
        """
        # Карта привязки клавиш к командам
        key_to_command = {
            pygame.K_LEFT: "move_left",
            pygame.K_RIGHT: "move_right",
            pygame.K_UP: "move_up",
            pygame.K_DOWN: "move_down",
            pygame.K_b: "dig_plot",
            pygame.K_s: "plant_seed",
            pygame.K_SPACE: "action_primary",
        }

        command_key = key_to_command.get(event.key)
        if command_key:
            result = self.registry.execute(command_key)
            self._add_event_from_result(result)

    def _handle_craft_input(self, event: pygame.event.Event) -> None:
        """Ввод в меню крафта."""
        result = self.craft_menu.handle_input(event, self.player)
        self._add_event_from_result(result)

    def _handle_shop_input(self, event: pygame.event.Event) -> None:
        """Ввод в меню магазина."""
        result = self.shop_menu.handle_input(event, self.player)
        self._add_event_from_result(result)
