from typing import TYPE_CHECKING
from game.entities.npc.base import NPC
from game.core.fsm.fsm import FSM
from game.core.pathfinding.astar import PathFinder
from game.entities.npc.states.bird_states import WalkState, AttackState
from game.core.enums import CellType
from game.config.settings import BIRD_PROTECTION_RADIUS

if TYPE_CHECKING:
    from game.world.world import World
    from game.entities.player import Player

class Target:
    """Простой объект-обертка для координат, чтобы работал distance_to"""
    def __init__(self, x, y):
        self.x = x
        self.y = y

class PestBird(NPC):
    def __init__(self, x: int, y: int, world: "World", player: "Player"):
        super().__init__(x, y, "bird")
        self.world = world
        self.player = player
        self.pathfinder = PathFinder(world)

        self.fsm = FSM()
        self.walk_state = WalkState(self)
        self.attack_state = AttackState(self)
        self.fsm.add_state("walk", self.walk_state)
        self.fsm.add_state("attack", self.attack_state)
        self.fsm.set_state("walk")

    def update(self) -> None:
        super().update()
        plots = self._get_vulnerable_plots()
        current_state = self.fsm.current_state_name

        if plots and current_state != "attack":
            target_coords = min(plots, key=lambda c: self.distance_to(Target(c[0], c[1])))
            self.attack_state.set_target(*target_coords)
            self.fsm.set_state("attack")
        
    def _get_vulnerable_plots(self):
        """Поиск незащищенных грядок"""
        vulnerable = []
        for y in range(self.world.rows):
            for x in range(self.world.cols):
                cell = self.world.get_cell(x, y)
                wrong_types = [CellType.EMPTY, CellType.FARM_PLOT, CellType.TREE, CellType.STONE]
                if cell not in wrong_types:
                    dist_to_player = self.distance_to(self.player)
                    if dist_to_player > BIRD_PROTECTION_RADIUS:
                        vulnerable.append((x, y))
        return vulnerable