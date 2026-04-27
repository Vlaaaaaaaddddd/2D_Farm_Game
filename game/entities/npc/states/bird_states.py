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
    
    def enter(self, **kwargs) -> None:
        """Выбор случайной точки"""
        self._generate_random_path()
    
    def on_step(self) -> None:
        """Сканим грядки только в момент шага"""
        target_plot = self._find_target_plot()
        if target_plot:
            self.npc.fsm.set_state("attack", target_pos=target_plot)
    
    def on_path_end(self) -> None:
        """Если дошли до конца случайного пути, строим новый"""
        self._generate_random_path()
            
    def exit(self) -> None:
        self.reset_movement()

    def _generate_random_path(self) -> None:
        """Генерация нового пути"""
        self.path = []
        self.path_index = 0
        for _ in range(20): #Ограничиваем попытки, если игрок зачадил всю карту 
            tx, ty = random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1)
            if self.npc.world.get_cell(tx, ty) == CellType.EMPTY:
                if self.move_to((tx, ty)):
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
    
    def enter(self, target_pos=None, **kwargs) -> None:
        """строим путь к цели"""
        if target_pos is not None:
            self.target_pos = target_pos
        if self.target_pos:
            self.move_to(self.target_pos)
        else:
            self.npc.fsm.set_state("walk")

    def on_path_end(self) -> None:
        """Как только дошли до цели, атакуем и уходим"""
        if self.target_pos:
            self.npc.world.destroy_crop(*self.target_pos)
        self.npc.fsm.set_state("walk")

    def exit(self) -> None:
        """Очистка целей при выходе из атаки"""
        self.target_pos = None
        self.reset_movement()
        
