"""Состояние SLEEP — торговец спит в точке спавна."""
import random
from game.core.fsm.state import State
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.entities.npc.merchant import Merchant


class SleepState(State):
    """
    Состояние: Торговец спит/отдыхает в точке спавна.

    Поведение:
    - Стоит на месте (в точке спавна)
    - Если игрок рядом и нажал TAB — открывается магазин
    - Через случайное время — переходит в WALK (начинает новый круг)
    """

    def __init__(self, merchant: "Merchant"):
        """
        Инициализация.

        Args:
            merchant: Ссылка на торговца
        """
        # TODO: Сохрани ссылку на merchant
        # TODO: Можно добавить sleep_timer — сколько кадров спать
        pass

    def enter(self) -> None:
        """Вызывается при входе в состояние."""
        # TODO: Верни торговца в точку спавна:
        # merchant._x = merchant.sleep_point[0]
        # merchant._y = merchant.sleep_point[1]
        #
        # TODO: Установи случайный таймер сна:
        # self.sleep_timer = random.randint(100, 300)  # кадров
        pass

    def update(self) -> None:
        """Вызывается каждый кадр."""
        # TODO: Основная логика:
        # 1. Уменьши sleep_timer на 1
        # 2. Если sleep_timer <= 0 — переключись на WALK
        #    merchant.fsm.set_state("walk")
        #
        # 3. (Опционально) Проверь, рядом ли игрок
        #    Если да — можно отобразить подсказку "TAB - магазин"
        pass

    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        # TODO: Можно добавить сообщение "Торговец проснулся!"
        pass
