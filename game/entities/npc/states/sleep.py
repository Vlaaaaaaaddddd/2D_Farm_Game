import random
from game.core.fsm.state import State
from game.config.settings import MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.entities.npc.merchant import Merchant


class SleepState(State):
    """
    Состояние. Торговец спит в точке спавна
    """

    def __init__(self, merchant: "Merchant"):
        self.merchant = merchant
        self.sleep_timer = 0

    def enter(self) -> None:
        sx, sy = self.merchant.sleep_point
        # self.merchant.set_cell(sx, sy)
        self.merchant.texture_name = "merchant_sleep"

        self.sleep_timer = random.randint(MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX)

    def update(self) -> None:
        self.sleep_timer -= 1
        if self.sleep_timer <= 0:
            self.merchant.fsm.set_state("walk")

    def exit(self) -> None:
        pass