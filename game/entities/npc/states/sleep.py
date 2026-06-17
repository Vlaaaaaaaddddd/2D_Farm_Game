import random
from game.core.fsm import State
from game.config.settings import MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX
from game.config.enums import WeatherType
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

    def enter(self, **kwargs) -> None:
        sleep_timer = kwargs.get("sleep_timer")
        if sleep_timer is not None:
            self.sleep_timer = sleep_timer
        else:
            self.sleep_timer = random.randint(MERCHANT_SLEEP_MIN, MERCHANT_SLEEP_MAX)

    def update(self) -> None:
        weather = self.merchant.weather_system.current_weather
        if weather in (WeatherType.RAIN, WeatherType.DROUGHT):
            return
        self.sleep_timer -= 1
        if self.sleep_timer <= 0:
            self.merchant.fsm.set_state("walk")

    def exit(self) -> None:
        pass