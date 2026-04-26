"""Базовый класс NPC."""
import math
from game.core.fsm.fsm import FSM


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

    def distance_to(self, other) -> float:
        """
        Вычислить расстояние до другого объекта.

        Args:
            other: Объект с атрибутами x и y (например, Player)

        Returns:
            Расстояние
        """
        dx = self._x - other.x
        dy = self._y - other.y
        return math.sqrt(dx**2 + dy**2)
