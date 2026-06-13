from typing import TYPE_CHECKING

from game.entities.npc.base import NPC
from game.core.pathfinding import PathFinder
from game.entities.npc.states import BirdAttackState, BirdWalkState, IdleState

if TYPE_CHECKING:
    from game.world.world import World
    from game.entities.player import Player


class PestBird(NPC):
    def __init__(self, x: int, y: int, world, weather_system):
        super().__init__(x, y)
        self.world = world
        self.weather_system = weather_system
        self.pathfinder = PathFinder(world)

        self.add_states({
            "walk": BirdWalkState(self),
            "attack": BirdAttackState(self),
            "idle": IdleState(self),
        })
        self.flock = None
        self.fsm.set_state("walk")
