"""Состояние WALK — торговец гуляет."""
import random
from game.entities.npc.states.base_move_state import BaseMoveState
from game.core.enums import CellType
from game.config.settings import MERCHANT_MOVE_INTERVAL, WIDTH_CELLS, HEIGHT_CELLS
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

    def enter(self) -> None:
        self.reset_movement() # Очищаем путь при входе
        self.waypoint_index = 0
        self.route = []
        self.npc.texture_name = "merchant"

        num_points = random.randint(3, 5)
        while len(self.route) < num_points:
            x = random.randint(0, WIDTH_CELLS - 1)
            y = random.randint(0, HEIGHT_CELLS - 1)
            cell = self.npc.world.get_cell(x, y)
            if cell != CellType.STONE:
                self.route.append((x, y))

        self.route.append(self.npc.sleep_point)
        self._find_path_to_next_waypoint()

    def update(self) -> None:
        if not self.update_movement():
            self.waypoint_index += 1
            if self.waypoint_index >= len(self.route):
                self.npc.fsm.set_state("sleep")
            else:
                self._find_path_to_next_waypoint()
    
    def _find_path_to_next_waypoint(self):
        target = self.route[self.waypoint_index]
        self.path = self.npc.pathfinder.find_path((self.npc.x, self.npc.y), target)
        self.path_index = 0

    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        self.route = []
        self.path = []
        self.path_index = 0
        self.waypoint_index = 0
