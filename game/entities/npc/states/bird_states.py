"""Состояния цыпочки"""
import random
import math
from game.entities.npc.states.base_move_state import BaseMoveState
from game.core.enums import CellType
from game.config.settings import WIDTH_CELLS, HEIGHT_CELLS, BIRD_MOVE_INTERVAL, BIRD_PROTECTION_RADIUS
from typing import TYPE_CHECKING, List, Tuple, Optional

if TYPE_CHECKING:
    from game.entities.npc.pest_bird import PestBird

class WalkState(BaseMoveState):
    """
    Состояние: птица ищет случайную точку и параллельно высматривает грядки
    """

    def __init__(self, bird: "PestBird"):
        super().__init__(bird, BIRD_MOVE_INTERVAL)

    
    def enter(self) -> None:
        """Выбор случайной точки"""
        self._generate_random_path()

    def update(self) -> None:
        target_plot = self._find_target_plot()
        if target_plot:
            self.npc.fsm.states["attack"].set_target(*target_plot)
            self.npc.fsm.set_state("attack")
            return
        if not self.update_movement():
            self._generate_random_path()
            
    def exit(self) -> None:
        self.path = []
        self.path_index = 0

    def _generate_random_path(self) -> None:
        """Генерация нового пути"""
        self.path = []
        self.path_index = 0
        for _ in range(20):
            tx = random.randint(0, WIDTH_CELLS - 1)
            ty = random.randint(0, HEIGHT_CELLS - 1)
            if self.npc.world.get_cell(tx, ty) == CellType.EMPTY:
                new_path = self.npc.pathfinder.find_path((self.npc.x, self.npc.y), (tx, ty))
                if new_path:
                    self.path = new_path
                    break

    def _find_target_plot(self) -> Optional[Tuple[int, int]]:
        """Ищет ближайшую незащищенную грядку."""
        vulnerable = []
        px, py = self.npc.player.x, self.npc.player.y 
        for y in range(self.npc.world.rows):
            for x in range(self.npc.world.cols):
                cell = self.npc.world.get_cell(x, y)
                if cell not in (CellType.EMPTY, CellType.FARM_PLOT, CellType.TREE, CellType.STONE):
                    # Дистанция от грядки до игрока
                    dist_to_player = math.hypot(x - px, y - py)
                    if dist_to_player > BIRD_PROTECTION_RADIUS:
                        vulnerable.append((x, y))
        if not vulnerable:
            return None

        # Находим ближайшую к птице грядку
        bx, by = self.npc.x, self.npc.y
        return min(vulnerable, key=lambda c: math.hypot(c[0] - bx, c[1] - by))

class AttackState(BaseMoveState):
    """Птица атакует грядку, когда игрок отошел"""
    def __init__(self, bird: "PestBird"):
        super().__init__(bird, BIRD_MOVE_INTERVAL)
        self.target_pos = None

    def set_target(self, x: int, y: int):
        """Установить грядку, в кторую целимся"""
        self.target_pos = (x, y)
    
    def enter(self) -> None:
        """строим путь к цели"""
        if self.target_pos:
            start = (self.npc.x, self.npc.y)
            self.path = self.npc.pathfinder.find_path(start, self.target_pos)
            self.path_index = 0

    def update(self) -> None:
        if not self.update_movement():
            if self.target_pos:
                self.npc.world.destroy_crop(*self.target_pos)
            self.npc.fsm.set_state("walk")

    def exit(self) -> None:
        """Очистка целей при выходе из атаки"""
        self.target_pos = None
        self.path = []
        
