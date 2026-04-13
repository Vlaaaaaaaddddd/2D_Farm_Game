"""Состояние SLEEP — торговец спит в точке спавна."""
import random
from game.core.fsm.state import State
from game.config.settings import MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX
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
        self.merchant = merchant
        self.sleep_timer = 0

    def enter(self) -> None:
        """Вызывается при входе в состояние."""
        self.merchant._x = self.merchant.sleep_point[0]
        self.merchant._y = self.merchant.sleep_point[1]
        self.merchant.texture_name = "merchant_sleep"

        self.sleep_timer = random.randint(MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX)

    def update(self) -> None:
        """Вызывается каждый кадр."""
        self.sleep_timer -= 1
        if self.sleep_timer <= 0:
            self.merchant.fsm.set_state("walk")

    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        pass