from typing import TYPE_CHECKING
from game.entities.npc.base import NPC
from game.core.fsm.fsm import FSM
from game.core.pathfinding.astar import PathFinder
from game.entities.npc.states.bird_states import WalkState, AttackState
from game.entities.npc.states.idle import IdleState

if TYPE_CHECKING:
    from game.world.world import World
    from game.entities.player import Player

class PestBird(NPC):
    def __init__(self, x: int, y: int, world: "World", player: "Player"):
        super().__init__(x, y, "bird")
        self.world = world
        self.player = player
        self.pathfinder = PathFinder(world)
        
        self.add_states({
            "walk": WalkState(self),
            "attack": AttackState(self),
            "idle": IdleState(self)

        })
        self.fsm.set_state("walk")
