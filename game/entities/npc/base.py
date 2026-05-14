"""Базовый класс NPC."""
import math
from game.core.fsm.fsm import FSM
from game.core.enums import CellType

class NPC:
    """
    Базовый класс для всех NPC.

    Отвечает за:
    - Позицию NPC на карте
    - Текстуру для отрисовки
    - Базовое обновление (делегирование FSM)
    """

    def __init__(self, x: int, y: int, texture_name: str):
        """
        Инициализация NPC.

        Args:
            x: Начальная позиция X (в клетках)
            y: Начальная позиция Y (в клетках)
            texture_name: Ключ текстуры из TEXTURE_FILES
        """
        self._x = x
        self._y = y
        self.texture_name = texture_name
        self.fsm = FSM()

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y
    
    def add_states(self, states_dict: dict):
        for name, state in states_dict.items():
            self.fsm.add_state(name, state)

    def set_cell(self, x: int, y: int) -> None:
        self._x = x
        self._y = y

    def update(self) -> None:
        self.fsm.update()

    def push(self, dx: int, dy: int, world) -> bool:
        new_x = self._x + dx
        new_y = self._y + dy

        if not world.is_valid_position(new_x, new_y):
            return False

        if world.get_cell(new_x, new_y) == CellType.STONE:
            return False

        self.set_cell(new_x, new_y)

        if self.fsm.has_state("sleep") and self.fsm.current_state_name == "sleep":
            return True

        if self.fsm.has_state("idle"): 
            self.fsm.set_state("idle", duration=10)
        
        return True

    def distance_to(self, other) -> float:
        """
        Вычислить расстояние до другого объекта.

        Args:
            other: Объект с атрибутами x и y (например, Player)

        Returns:
            Расстояние
        """
        ox, oy = other.x, other.y
        return math.hypot(self._x - ox, self._y - oy)