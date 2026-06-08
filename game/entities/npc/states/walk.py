"""Состояние WALK — торговец гуляет."""
import random
from game.entities.npc.states.base_move_state import BaseMoveState
from game.config.enums import CellType, WeatherType
from game.config.settings import MERCHANT_MOVE_INTERVAL, WORLD_WIDTH_CELLS, WORLD_HEIGHT_CELLS
from typing import TYPE_CHECKING, List, Tuple

if TYPE_CHECKING:
    from game.entities.npc.merchant import Merchant


class WalkState(BaseMoveState):
    """
    Состояние: Торговец идёт по случайному маршруту
    """

    def __init__(self, merchant: "Merchant"):
        """
        Инициализация.

        Args:
            merchant: Ссылка на торговца
        """
        super().__init__(merchant, MERCHANT_MOVE_INTERVAL)
        self.route: List[Tuple[int, int]] = [] # Список точек маршрута
        self.waypoint_index: int = 0 # Какой элемент route сейчас цель

    def enter(self, **kwargs) -> None:
        super().reset_movement() # Очищаем путь при входе
        self.waypoint_index = 0
        self.route = []
        self.npc.texture_name = "merchant"

        num_points = random.randint(3, 5)
        while len(self.route) < num_points:
            x = random.randint(0, WORLD_WIDTH_CELLS - 1)
            y = random.randint(0, WORLD_HEIGHT_CELLS - 1)
            if self.npc.world.get_cell(x, y) != CellType.STONE:
                self.route.append((x, y))

        self.route.append(self.npc.sleep_point)
        self._find_path_to_next_waypoint()
    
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
