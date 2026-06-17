from game.bootstrap import GameSession
from game.config import (
    FOREST_SPREAD_CHANCE,
    FOREST_SPREAD_INTERVAL,
    GameState,
    RANDOM_TREE_CHANCE,
    WEATHER_CHANGE_INTERVAL,
)


class GameLoop:
    """Обновление состояния игры"""

    def __init__(self, session: GameSession | None = None):
        self.session = session
        self.state = GameState.GAME if session else GameState.MAIN_MENU
        self.tick = 0
        self.running = True

    def set_state(self, state: GameState) -> None:
        self.state = state

    def set_session(self, session: GameSession) -> None:
        self.session = session
        self.tick = 0

    def tick_frame(self, dt: float) -> None:
        self.dt = dt
        if self.session is None:
            return
        self.tick += 1
        self.update(dt)

    def update(self, dt: float) -> None:
        session = self.session
        if session is None:
            return

        session.event_manager.clear_old()

        if self.state != GameState.GAME:
            return

        if self.tick > 0 and self.tick % WEATHER_CHANGE_INTERVAL == 0:
            session.weather.update()

        session.world.update_plants(session.weather.growth_modifier)

        if self.tick > 0 and self.tick % FOREST_SPREAD_INTERVAL == 0:
            session.world.spread_forest(FOREST_SPREAD_CHANCE)

        session.world.random_spawn(RANDOM_TREE_CHANCE)
        for merchant in session.merchant_group.merchants:
            merchant.update()
        session.merchant_group.boids.apply(session.merchant_group.merchants)
        for bird in session.pest_bird_flock.birds:
            bird.update()
        session.pest_bird_flock.boids.apply(session.pest_bird_flock.birds)
