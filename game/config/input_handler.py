"""Обработчик ввода игрока."""
from __future__ import annotations
from typing import Callable
import pygame

from game.core.enums import GameState, CellType
from game.entities import Player
from game.world import World
from game.ui import CraftMenu, ShopMenu
from game.core.events import EventManager


class InputHandler:
    """Обрабатывает все события ввода."""

    def __init__(
        self,
        player: Player,
        world: World,
        craft_menu: CraftMenu,
        shop_menu: ShopMenu,
        on_state_change: Callable[[GameState], None],
        event_manager: EventManager,
    ):
        self.player = player
        self.world = world
        self.craft_menu = craft_menu
        self.shop_menu = shop_menu
        self.on_state_change = on_state_change
        self.event_manager = event_manager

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
        """Ввод в режиме игры."""
        # Движение
        if event.key == pygame.K_LEFT:
            self.player.move(-1, 0, self.world)
        elif event.key == pygame.K_RIGHT:
            self.player.move(1, 0, self.world)
        elif event.key == pygame.K_UP:
            self.player.move(0, -1, self.world)
        elif event.key == pygame.K_DOWN:
            self.player.move(0, 1, self.world)

        # Действия
        elif event.key == pygame.K_SPACE:
            self._action_primary()
        elif event.key == pygame.K_b:
            result = self.player.dig_plot(self.world)
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)
        elif event.key == pygame.K_s:
            result = self.player.plant_seed(self.world)
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)

    def _action_primary(self) -> None:
        """Основное действие (SPACE)."""
        cell = self.world.get_cell(self.player.x, self.player.y)

        if cell == CellType.TREE:
            result = self.player.chop_tree(self.world)
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)
        elif cell in (CellType.PLANTED, CellType.STAGE_3):
            result = self.player.harvest_crop(self.world)
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)

    def _handle_craft_input(self, event: pygame.event.Event) -> None:
        """Ввод в меню крафта."""
        result = self.craft_menu.handle_input(event, self.player)
        if result:
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)

    def _handle_shop_input(self, event: pygame.event.Event) -> None:
        """Ввод в меню магазина."""
        result = self.shop_menu.handle_input(event, self.player)
        if result:
            event_type = "success" if result[0] else "error"
            self.event_manager.add(result[1], event_type)
