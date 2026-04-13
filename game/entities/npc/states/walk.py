"""Состояние WALK — торговец гуляет."""
import random
from game.core.fsm.state import State
from game.core.enums import CellType
from game.config.settings import WIDTH_CELLS, HEIGHT_CELLS, MERCHANT_MOVE_INTERVAL
from typing import TYPE_CHECKING, List, Tuple

if TYPE_CHECKING:
    from game.entities.npc.merchant import Merchant


class WalkState(State):
    """
    Состояние: Торговец идёт по случайному маршруту.

    Поведение:
    - Генерирует случайный набор точек (3-5 точек)
    - Для каждой точки строит путь через A* (обходит препятствия)
    - Идёт по построенному пути
    - Когда все точки пройдены — возвращается в точку спавна
    - Когда вернулся — переключается на SLEEP
    """

    def __init__(self, merchant: "Merchant"):
        """
        Инициализация.

        Args:
            merchant: Ссылка на торговца
        """
        self.merchant = merchant
        self.route: List[Tuple[int, int]] = []
        self.path: List[Tuple[int, int]] = []
        self.path_index: int = 0
        self.waypoint_index: int = 0
        self.move_timer: int = 0

    def enter(self) -> None:
        """
        Вызывается при входе в состояние.

        Здесь генерируется случайный маршрут.
        """
        self.route = []
        self.path = []
        self.path_index = 0
        self.waypoint_index = 0
        self.merchant.texture_name = "merchant"

        num_points = random.randint(3, 5)
        while len(self.route) < num_points:
            x = random.randint(0, WIDTH_CELLS - 1)
            y = random.randint(0, HEIGHT_CELLS - 1)
            cell = self.merchant.world.get_cell(x, y)
            if cell != CellType.STONE:
                self.route.append((x, y))

        self.route.append(self.merchant.sleep_point)

    def update(self) -> None:
        """Вызывается каждый кадр."""
        self.move_timer += 1
        if self.move_timer >= MERCHANT_MOVE_INTERVAL:
            self.move_timer = 0

            if not self.route:
                self.merchant.fsm.set_state("sleep")
                return

            if not self.path or self.path_index >= len(self.path):
                self.waypoint_index += 1
                if self.waypoint_index >= len(self.route):
                    self.merchant.fsm.set_state("sleep")
                    return
                target = self.route[self.waypoint_index]
                start = (self.merchant.x, self.merchant.y)
                self.path = self.merchant.pathfinder.find_path(start, target)
                self.path_index = 0
                if not self.path:
                    return

            next_x, next_y = self.path[self.path_index]
            self.merchant._x = next_x
            self.merchant._y = next_y
            self.path_index += 1

    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        self.route = []
        self.path = []
        self.path_index = 0
        self.waypoint_index = 0
