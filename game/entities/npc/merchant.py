"""Класс торговца (Merchant NPC)."""
import pygame
from typing import Tuple, TYPE_CHECKING

from game.entities.npc.base import NPC
from game.core.fsm.fsm import FSM

if TYPE_CHECKING:
    from game.entities import Player


class Merchant(NPC):
    """
    NPC Торговец.

    Логика поведения:
    1. Стартует из точки спавна (sleep_point)
    2. Генерирует случайный круг по карте (3-5 точек)
    3. Идёт по каждой точке маршрута
    4. Возвращается в точку спавна
    5. Спит случайное время
    6. Повторяет цикл

    Состояния FSM:
    - SLEEP: Стоит в точке спавна, ждёт
    - WALK: Идёт по случайному маршруту
    """

    def __init__(self, x: int, y: int):
        """
        Инициализация торговца.

        Args:
            x: Начальная позиция X (точка спавна)
            y: Начальная позиция Y (точка спавна)
        """
        super().__init__(x, y, "merchant")

        # TODO: Сохрани точку спавна
        # self.sleep_point: Tuple[int, int] = (x, y)

        # TODO: Инициализируй FSM
        # self.fsm = FSM()
        # self.fsm.add_state("sleep", SleepState(self))
        # self.fsm.add_state("walk", WalkState(self))
        # self.fsm.set_state("sleep")

    @property
    def sleep_point(self) -> Tuple[int, int]:
        """Точка спавна (откуда начинает и куда возвращается)."""
        # TODO: Верни точку спавна
        pass

    def is_player_nearby(self, player: "Player", distance: int = 2) -> bool:
        """
        Проверить, что игрок рядом.

        Args:
            player: Объект игрока
            distance: Максимальное расстояние (в клетках)

        Returns:
            True если игрок рядом
        """
        # TODO: Вычисли расстояние до игрока
        # TODO: Верни True, если расстояние <= distance
        # Подсказка: использ метод self.distance_to(player)
        pass
