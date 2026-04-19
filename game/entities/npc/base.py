"""Базовый класс NPC."""
import math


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

    @property
    def x(self) -> int:
        """Позиция X."""
        return self._x

    @property
    def y(self) -> int:
        """Позиция Y."""
        return self._y

    def set_cell(self, x: int, y: int) -> None:
        """Установить позицию NPC на сетке."""
        self._x = x
        self._y = y

    def update(self) -> None:
        """
        Обновить состояние NPC.

        Вызывается каждый кадр в игровом цикле.
        """
        fsm = getattr(self, 'fsm', None)
        if fsm is not None:
            fsm.update()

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
