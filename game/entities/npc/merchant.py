"""Класс торговца (Merchant NPC)."""
from typing import Tuple, TYPE_CHECKING

from game.entities.npc.base import NPC
from game.core.fsm.fsm import FSM
from game.core.errors import Errors
from game.entities.npc.states import SleepState, WalkState
from game.core.pathfinding import PathFinder
from game.config.settings import PLAYER_NEARBY_DISTANCE

if TYPE_CHECKING:
    from game.core.interfaces import IWorld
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

    def __init__(self, x: int, y: int, world: "IWorld"):
        """
        Инициализация торговца.

        Args:
            x: Начальная позиция X (точка спавна)
            y: Начальная позиция Y (точка спавна)
            world: Объект мира для проверки клеток
        """
        super().__init__(x, y, "merchant")

        self._sleep_point: Tuple[int, int] = (x, y)
        self.world = world
        self.pathfinder = PathFinder(world)
        self.fsm = FSM()
        self.fsm.add_state("sleep", SleepState(self))
        self.fsm.add_state("walk", WalkState(self))
        self.fsm.set_state("sleep")

    @property
    def sleep_point(self) -> Tuple[int, int]:
        """Точка спавна (откуда начинает и куда возвращается)."""
        return self._sleep_point

    def is_player_nearby(self, player: "Player", distance: int = 1) -> bool:
        """
        Проверить, что игрок рядом.

        Args:
            player: Объект игрока
            distance: Максимальное расстояние (в клетках)

        Returns:
            True если игрок рядом
        """
        return self.distance_to(player) <= distance
    
    def give_state(self) -> bool:
        if self.fsm.current_state_name == "sleep": 
            return False
        return True

    def try_open_shop(self, player) -> Tuple[bool, str]:
        """Проверка условий для открытия магазина"""
        if not self.is_player_nearby(player, PLAYER_NEARBY_DISTANCE):
            return False, Errors.MERCHANT_TOO_FAR
        if not self.give_state():
            return False, Errors.MERCHANT_SLEEPING
        return True , ""

