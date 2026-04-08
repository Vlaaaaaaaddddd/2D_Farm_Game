"""Базовый класс NPC."""
import math


class NPC:
    """
    Базовый класс для всех NPC.

    Отвечает за:
    - Позицию NPC на карте
    - Базовое обновление (делегирование FSM)
    """

    def __init__(self, x: int, y: int):
        """
        Инициализация NPC.

        Args:
            x: Начальная позиция X (в клетках)
            y: Начальная позиция Y (в клетках)
        """
        self._x = x
        self._y = y

    @property
    def x(self) -> int:
        """Позиция X."""
        return self._x

    @property
    def y(self) -> int:
        """Позиция Y."""
        return self._y

    def update(self) -> None:
        """
        Обновить состояние NPC.

        Вызывается каждый кадр в игровом цикле.
        """
        if hasattr(self, 'fsm') and self.fsm is not None:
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
