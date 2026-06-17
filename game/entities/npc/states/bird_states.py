import random
import math
from game.entities.npc.states.base_move_state import BaseMoveState
from game.config.enums import CellType
from game.core.boids import clamp_boid_offset
from game.config.settings import (
    WORLD_WIDTH_CELLS,
    WORLD_HEIGHT_CELLS,
    BIRD_MOVE_INTERVAL,
    BIRD_PROTECTION_RADIUS,
    BIRD_BOID_TARGET_OFFSET_CLAMP,
)
from typing import TYPE_CHECKING, List, Tuple, Optional

if TYPE_CHECKING:
    from game.entities.npc.pest_bird import PestBird


class BirdWalkState(BaseMoveState):
    """Птица ищет случайную точку и параллельно высматривает грядки"""

    def __init__(self, bird: "PestBird"):
        super().__init__(bird, BIRD_MOVE_INTERVAL)
    
    def enter(self, **kwargs) -> None:
        """Выбор случайной точки"""
        self._generate_random_path()
    
    def _generate_random_path(self) -> None:
        """Генерация нового пути"""
        tx = random.randint(0, WORLD_WIDTH_CELLS - 1)
        ty = random.randint(0, WORLD_HEIGHT_CELLS - 1)

        flock = self.npc.flock
        if flock and len(flock.birds) >= 2:
            ox, oy = flock.boids.offset_for(self.npc, flock.birds)
            tx += clamp_boid_offset(ox, BIRD_BOID_TARGET_OFFSET_CLAMP)
            ty += clamp_boid_offset(oy, BIRD_BOID_TARGET_OFFSET_CLAMP)
            tx = max(0, min(WORLD_WIDTH_CELLS - 1, tx))
            ty = max(0, min(WORLD_HEIGHT_CELLS - 1, ty))

        if self.npc.world.get_cell(tx, ty) == CellType.EMPTY:
            if not self.move_to((tx, ty)):
                self.npc.fsm.set_state("idle", duration=20)
        else:
            self.npc.fsm.set_state("idle", duration=5)
    
    def _find_target_plot(self) -> Optional[Tuple[int, int]]:
        """Ищет ближайшую незащищенную грядку"""
        active_crops = self.npc.world.active_crops
        if not active_crops:
            return None

        vulnerable = []
        for (x, y) in active_crops:
            if not self.npc.world.is_area_protected(x, y, BIRD_PROTECTION_RADIUS):
                vulnerable.append((x, y))

        if not vulnerable:
            return None

        bx, by = self.npc.x, self.npc.y
        return min(vulnerable, key=lambda c: math.hypot(c[0] - bx, c[1] - by))
        
    def on_step(self) -> None:
        """Сканим грядки только в момент шага"""
        target_plot = self._find_target_plot()
        if target_plot:
            self.npc.fsm.set_state("attack", target_pos=target_plot)

    def on_path_end(self) -> None:
        """Если дошли до конца случайного пути, строим новый"""
        self.npc.fsm.set_state("idle")
            
    def exit(self) -> None:
        self.reset_movement()


class BirdAttackState(BaseMoveState):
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
        
    def on_step(self) -> None:
        if not self.target_pos:
            self.npc.fsm.set_state("walk")
            return
        tx, ty = self.target_pos
        if self.npc.world.is_area_protected(tx, ty, BIRD_PROTECTION_RADIUS) or (tx, ty) not in self.npc.world.active_crops:
            self.npc.fsm.set_state("walk")

    def on_path_end(self) -> None:
        """Как только дошли до цели, атакуем и уходим"""
        if self.target_pos:
            self.npc.world.destroy_crop(*self.target_pos)
            self.npc.sound_manager.play("attack")
        self.npc.fsm.set_state("walk")

    def exit(self) -> None:
        """Очистка целей при выходе из атаки"""
        self.target_pos = None
        self.reset_movement()
        
