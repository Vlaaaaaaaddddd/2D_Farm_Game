"""Состояние WALK — торговец гуляет."""
import random
from typing import TYPE_CHECKING, List, Tuple

from game.core.boids import clamp_boid_offset
from game.entities.npc.states.base_move_state import BaseMoveState
from game.config.enums import CellType, WeatherType
from game.config.settings import (
    MERCHANT_BOID_TARGET_OFFSET_CLAMP,
    MERCHANT_MOVE_INTERVAL,
    WORLD_WIDTH_CELLS,
    WORLD_HEIGHT_CELLS,
)

if TYPE_CHECKING:
    from game.entities.npc.merchant import Merchant


class MerchantWalkState(BaseMoveState):
    """Торговец идёт по случайному маршруту"""

    def __init__(self, merchant: "Merchant"):
        super().__init__(merchant, MERCHANT_MOVE_INTERVAL)
        self.route: List[Tuple[int, int]] = []
        self.waypoint_index: int = 0

    def enter(self, **kwargs) -> None:
        super().reset_movement()
        self.waypoint_index = 0
        self.route = []

        num_points = random.randint(3, 5)
        while len(self.route) < num_points:
            x, y = self._random_waypoint()
            if self.npc.world.get_cell(x, y) != CellType.STONE:
                self.route.append((x, y))

        self.route.append(self.npc.sleep_point)
        self._find_path_to_next_waypoint()

    def _random_waypoint(self) -> Tuple[int, int]:
        x = random.randint(0, WORLD_WIDTH_CELLS - 1)
        y = random.randint(0, WORLD_HEIGHT_CELLS - 1)

        group = self.npc.group
        if group and len(group.merchants) >= 2:
            ox, oy = group.boids.offset_for(self.npc, group.merchants)
            x += clamp_boid_offset(ox, MERCHANT_BOID_TARGET_OFFSET_CLAMP)
            y += clamp_boid_offset(oy, MERCHANT_BOID_TARGET_OFFSET_CLAMP)
            x = max(0, min(WORLD_WIDTH_CELLS - 1, x))
            y = max(0, min(WORLD_HEIGHT_CELLS - 1, y))

        return x, y

    def on_step(self) -> None:
        weather = self.npc.weather_system.current_weather
        if weather in (WeatherType.RAIN, WeatherType.DROUGHT):
            self.npc.fsm.set_state("sleep")

    def on_path_end(self) -> None:
        """Логика перехода к следующей точке или ко сну."""
        self.waypoint_index += 1
        if self.waypoint_index >= len(self.route):
            self.npc.fsm.set_state("sleep")
        else:
            self._find_path_to_next_waypoint()

    def _find_path_to_next_waypoint(self):
        target = self.route[self.waypoint_index]
        self.move_to(target)

    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        self.route.clear()
        self.waypoint_index = 0
        super().reset_movement()
