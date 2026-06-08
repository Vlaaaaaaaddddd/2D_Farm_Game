"""Сборка игровой сессии: связывание мира, сущностей и UI."""
from dataclasses import dataclass
from typing import Callable

import pygame

from game.config import (
    BIRD_SPAWN,
    EventManager,
    GameState,
    MERCHANT_SPAWN,
    PLAYER_SPAWN,
)
from game.core import WeatherSystem
from game.core.input_handler import InputHandler
from game.entities import Player
from game.entities.npc.merchant import Merchant
from game.entities.npc.pest_bird import PestBird
from game.ui import BuildMenu, MerchantMenu, Renderer
from game.world import World


@dataclass
class GameSession:
    """Собранные зависимости одной игровой сессии."""

    world: World
    player: Player
    renderer: Renderer
    merchant_menu: MerchantMenu
    build_menu: BuildMenu
    event_manager: EventManager
    weather: WeatherSystem
    merchant: Merchant
    pest_bird: PestBird
    npcs: list
    input_handler: InputHandler


def build_game_session(
    screen: pygame.Surface,
    on_state_change: Callable[[GameState], None],
) -> GameSession:
    """Создать и связать все игровые объекты."""
    world = World()
    player = Player(*PLAYER_SPAWN)
    world.register_protector(player)

    renderer = Renderer(screen)
    merchant_menu = MerchantMenu(screen)
    build_menu = BuildMenu(screen)
    event_manager = EventManager()
    weather = WeatherSystem(event_manager)

    merchant = Merchant(*MERCHANT_SPAWN, world, weather)
    pest_bird = PestBird(*BIRD_SPAWN, world, weather)
    npcs = [merchant, pest_bird]

    input_handler = InputHandler(
        player=player,
        world=world,
        merchant_menu=merchant_menu,
        build_menu=build_menu,
        on_state_change=on_state_change,
        event_manager=event_manager,
        npcs=npcs,
    )

    return GameSession(
        world=world,
        player=player,
        renderer=renderer,
        merchant_menu=merchant_menu,
        build_menu=build_menu,
        event_manager=event_manager,
        weather=weather,
        merchant=merchant,
        pest_bird=pest_bird,
        npcs=npcs,
        input_handler=input_handler,
    )
