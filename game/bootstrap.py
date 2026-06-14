"""Сборка игровой сессии: связывание мира, сущностей и UI."""
from dataclasses import dataclass
from typing import Callable

import pygame

from game.config import (
    EventManager,
    GameState,
    PLAYER_SPAWN,
)
from game.core import WeatherSystem
from game.core.input_handler import InputHandler
from game.entities import Player
from game.entities.npc import MerchantGroup, PestBirdFlock
from game.ui import BuildMenu, MerchantMenu, Renderer
from game.world import World


@dataclass
class GameSession:
    """Класс регистрации игровой сессии"""

    world: World
    player: Player
    renderer: Renderer
    merchant_menu: MerchantMenu
    build_menu: BuildMenu
    event_manager: EventManager
    weather: WeatherSystem
    merchant_group: MerchantGroup
    pest_bird_flock: PestBirdFlock
    npcs: list
    input_handler: InputHandler


def build_game_session(
    screen: pygame.Surface,
    on_state_change: Callable[[GameState], None],
) -> GameSession:

    world = World()
    player = Player(*PLAYER_SPAWN)
    world.register_protector(player)

    renderer = Renderer(screen)
    merchant_menu = MerchantMenu(screen)
    build_menu = BuildMenu(screen)
    event_manager = EventManager()
    weather = WeatherSystem(event_manager)

    merchant_group = MerchantGroup.create(world, weather)
    pest_bird_flock = PestBirdFlock.create(world, weather)
    npcs = [*merchant_group.merchants, *pest_bird_flock.birds]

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
        merchant_group=merchant_group,
        pest_bird_flock=pest_bird_flock,
        npcs=npcs,
        input_handler=input_handler,
    )
