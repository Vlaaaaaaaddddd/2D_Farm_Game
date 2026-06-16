"""Класс торговца (Merchant NPC)."""
from typing import Tuple, TYPE_CHECKING

from game.entities.npc.base import NPC
from game.config.errors import Errors
from game.entities.npc.states import IdleState, MerchantWalkState, SleepState
from game.core.pathfinding import PathFinder
from game.config.settings import PLAYER_NEARBY_DISTANCE

if TYPE_CHECKING:
    from game.core.interfaces import IWorld
    from game.entities import Player


class Merchant(NPC):
    """
    NPC Торговец
    """

    def __init__(self, x: int, y: int, world: "IWorld", weather_system: "WeatherSystem"):
        super().__init__(x, y)

        self._sleep_point: Tuple[int, int] = (x, y)
        self.world = world
        self.weather_system = weather_system
        self.pathfinder = PathFinder(world)
        self.add_states({
            "sleep": SleepState(self),
            "walk": MerchantWalkState(self), 
            "idle": IdleState(self)
        })
        self.group = None
        self.fsm.set_state("sleep")

    def to_dict(self) -> dict:
        data = {
            "x": self.x,
            "y": self.y,
            "state": self.fsm.current_state_name
        }
        if data["state"] == "sleep":
            data["sleep_timer"] = self.fsm.states["sleep"].sleep_timer
        elif data["state"] == "idle":
            data["timer"] = self.fsm.states["idle"].timer
        return data

    def from_dict(self, data: dict) -> None:
        self.set_cell(data["x"], data["y"])


        state_name = data["state"]
        kwargs = {}
        if state_name == "sleep" and "sleep_timer" in data:
            kwargs["sleep_timer"] = data["sleep_timer"]
        elif state_name == "idle" and "timer" in data:
            kwargs["duration"] = data["timer"]

        self.fsm.set_state(state_name, **kwargs)


    @property
    def sleep_point(self) -> Tuple[int, int]:
        """Точка спавна (откуда начинает и куда возвращается)"""
        return self._sleep_point

    def is_player_nearby(self, player: "Player", distance: int = 1) -> bool:
        """
        Проверить, что игрок рядом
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


