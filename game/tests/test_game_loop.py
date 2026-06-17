from unittest.mock import MagicMock

import pytest

from game.bootstrap import GameSession
from game.config import FOREST_SPREAD_INTERVAL, GameState, WEATHER_CHANGE_INTERVAL
from game.game_loop import GameLoop


@pytest.fixture
def game_loop():
    world = MagicMock()
    weather = MagicMock()
    weather.growth_modifier = 1.5
    merchant = MagicMock()
    merchant_group = MagicMock()
    merchant_group.merchants = [merchant]
    pest_bird = MagicMock()
    pest_bird_flock = MagicMock()
    pest_bird_flock.birds = [pest_bird]
    event_manager = MagicMock()

    session = GameSession(
        world=world,
        player=MagicMock(),
        renderer=MagicMock(),
        merchant_menu=MagicMock(),
        build_menu=MagicMock(),
        event_manager=event_manager,
        weather=weather,
        merchant_group=merchant_group,
        pest_bird_flock=pest_bird_flock,
        npcs=[merchant, pest_bird],
        input_handler=MagicMock(),
    )
    return GameLoop(session), world, weather, merchant, pest_bird_flock, event_manager


@pytest.mark.parametrize("menu_state", [GameState.SHOP, GameState.BUILD_MENU])
def test_update_pauses_simulation_in_menus(game_loop, menu_state):
    loop, world, weather, merchant, pest_bird_flock, event_manager = game_loop
    loop.state = menu_state
    loop.tick = 10

    loop.update(0.016)

    event_manager.clear_old.assert_called_once()
    weather.update.assert_not_called()
    world.update_plants.assert_not_called()
    world.spread_forest.assert_not_called()
    world.random_spawn.assert_not_called()
    merchant.update.assert_not_called()
    pest_bird_flock.birds[0].update.assert_not_called()


def test_update_runs_simulation_in_game_state(game_loop):
    loop, world, weather, merchant, pest_bird_flock, event_manager = game_loop
    loop.state = GameState.GAME
    loop.tick = 10

    loop.update(0.016)

    event_manager.clear_old.assert_called_once()
    world.update_plants.assert_called_once_with(1.5)
    world.random_spawn.assert_called_once()
    merchant.update.assert_called_once()
    pest_bird_flock.birds[0].update.assert_called_once()


def test_set_session_resets_tick(game_loop):
    loop, _, _, _, _, _ = game_loop
    loop.tick = 42

    new_session = GameSession(
        world=MagicMock(),
        player=MagicMock(),
        renderer=MagicMock(),
        merchant_menu=MagicMock(),
        build_menu=MagicMock(),
        event_manager=MagicMock(),
        weather=MagicMock(),
        merchant_group=MagicMock(merchants=[]),
        pest_bird_flock=MagicMock(birds=[]),
        npcs=[],
        input_handler=MagicMock(),
    )
    loop.set_session(new_session)

    assert loop.tick == 0
    assert loop.session is new_session


def test_weather_and_forest_skip_tick_zero_and_run_on_interval(game_loop):
    loop, world, weather, merchant, pest_bird_flock, _ = game_loop
    loop.state = GameState.GAME

    loop.tick = 0
    loop.update(0.016)
    weather.update.assert_not_called()
    world.spread_forest.assert_not_called()

    weather.update.reset_mock()
    world.spread_forest.reset_mock()

    loop.tick = WEATHER_CHANGE_INTERVAL
    loop.update(0.016)
    weather.update.assert_called_once()
    world.spread_forest.assert_not_called()

    weather.update.reset_mock()
    world.spread_forest.reset_mock()

    loop.tick = FOREST_SPREAD_INTERVAL
    loop.update(0.016)
    weather.update.assert_not_called()
    world.spread_forest.assert_called_once()
