"""Базовый класс NPC."""
import pygame


class NPC:
    """
    Базовый класс для всех NPC.

    Отвечает за:
    - Позицию NPC на карте
    - Отрисовку
    - Базовое обновление (делегирование FSM)
    """

    def __init__(self, x: int, y: int, texture_name: str):
        """
        Инициализация NPC.

        Args:
            x: Начальная позиция X (в клетках)
            y: Начальная позиция Y (в клетках)
            texture_name: Название текстуры для отрисовки
        """
        # TODO: Сохрани позицию x, y
        # TODO: Сохрани название текстуры
        # TODO: Если нужно, инициализируй FSM здесь
        pass

    @property
    def x(self) -> int:
        """Позиция X."""
        # TODO: Верни позицию X
        pass

    @property
    def y(self) -> int:
        """Позиция Y."""
        # TODO: Верни позицию Y
        pass

    def update(self) -> None:
        """
        Обновить состояние NPC.

        Вызывается каждый кадр в игровом цикле.
        """
        # TODO: Вызови update у FSM (если используешь FSM)
        pass

    def draw(self, screen: pygame.Surface, cell_size: int) -> None:
        """
        Отрисовать NPC.

        Args:
            screen: Экран для отрисовки
            cell_size: Размер одной клетки в пикселях
        """
        # TODO:
        # 1. Создай pygame.Rect с позицией (x * cell_size, y * cell_size)
        # 2. Получи текстуру из TextureManager
        # 3. Отрисуй текстуру на экране
        # Подсказка: посмотри, как это сделано в PlayerRenderer
        pass

    def distance_to(self, other) -> float:
        """
        Вычислить расстояние до другого объекта.

        Args:
            other: Объект с атрибутами x и y (например, Player)

        Returns:
            Расстояние (евклидово)
        """
        # TODO: Вычисли расстояние по формуле:
        # sqrt((self.x - other.x)^2 + (self.y - other.y)^2)
        # Подсказка: import math, math.sqrt()
        pass
