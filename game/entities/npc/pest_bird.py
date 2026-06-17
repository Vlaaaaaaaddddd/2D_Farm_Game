from typing import TYPE_CHECKING

from game.entities.npc.base import NPC
from game.core.pathfinding import PathFinder
from game.entities.npc.states import BirdAttackState, BirdWalkState, IdleState

if TYPE_CHECKING:
    from game.world.world import World
    from game.entities.player import Player


class PestBird(NPC):
    def __init__(self, x: int, y: int, world, weather_system, sound_manager):
        super().__init__(x, y)
        self.world = world
        self.weather_system = weather_system
        self.sound_manager = sound_manager
        self.pathfinder = PathFinder(world)

        self.add_states({
            "walk": BirdWalkState(self),
            "attack": BirdAttackState(self),
            "idle": IdleState(self),
        })
        self.flock = None
        self.fsm.set_state("walk")

    def to_dict(self) -> dict:
        data = {
            "x": self.x,
            "y": self.y,
            "state": self.fsm.current_state_name
        }
        if data["state"] == "attack":
            target = self.fsm.states["attack"].target_pos
            data["target_pos"] = list(target) if target else None
        elif data["state"] == "idle":
            data["timer"] = self.fsm.states["idle"].timer
        return data

    def from_dict(self, data: dict) -> None:
        self.set_cell(data["x"], data["y"])

        state_name = data["state"]
        kwargs = {}
        if state_name == "attack" and "target_pos" in data and data["target_pos"]:
            kwargs["target_pos"] = tuple(data["target_pos"])
        elif state_name == "idle" and "timer" in data:
            kwargs["duration"] = data["timer"]

        self.fsm.set_state(state_name, **kwargs)
