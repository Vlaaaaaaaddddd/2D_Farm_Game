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
    pause_menu,
    on_save,
    on_toggle_music,
    intro_cutscene,
    sound_manager,
    save_data: dict = None,
) -> GameSession:

    if save_data:
        # Загрузка сохранения
        world = World(generate_new=False)
        world.from_dict(save_data["world"])
        
        player = Player(0, 0)  # Создаем игрока, потом перезаписываем его характеристики 
        player.from_dict(save_data["player"])
    
    else:
        # Новая игра
        world = World(generate_new=True)
        player = Player(*PLAYER_SPAWN)

    world.register_protector(player)

    renderer = Renderer(screen)
    merchant_menu = MerchantMenu(screen, sound_manager=sound_manager)
    build_menu = BuildMenu(screen, sound_manager=sound_manager)
    event_manager = EventManager()

    weather = WeatherSystem(event_manager)
    if save_data:
        weather.from_dict(save_data["weather"])

    merchant_group = MerchantGroup.create(world, weather)
    pest_bird_flock = PestBirdFlock.create(world, weather, sound_manager=sound_manager)
    if save_data:
        if "merchants" in save_data:
            merchant_group.from_dict(save_data["merchants"])
        if "pest_birds" in save_data:
            pest_bird_flock.from_dict(save_data["pest_birds"])
    npcs = [*merchant_group.merchants, *pest_bird_flock.birds]

    input_handler = InputHandler(
        player=player,
        world=world,
        merchant_menu=merchant_menu,
        build_menu=build_menu,
        pause_menu=pause_menu,
        on_save=on_save,
        on_state_change=on_state_change,
        on_toggle_music=on_toggle_music,
        intro_cutscene=intro_cutscene,
        event_manager=event_manager,
        npcs=npcs,
        sound_manager=sound_manager,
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
