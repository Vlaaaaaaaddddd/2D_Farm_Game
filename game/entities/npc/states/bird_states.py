"""Состояния цыпочки"""
import random
import math
from game.entities.npc.states.base_move_state import BaseMoveState
from game.entities.npc.states.idle import IdleState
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
    
    def _generate_random_path(self) -> None:
        """Генерация нового пути"""
        tx = random.randint(0, WIDTH_CELLS - 1)
        ty = random.randint(0, HEIGHT_CELLS - 1)

        if self.npc.world.get_cell(tx, ty) == CellType.EMPTY:
            if not self.move_to((tx, ty)):
                self.npc.fsm.set_state("idle", duration=20)
        else:
            self.npc.fsm.set_state("idle", duration=5)
    
    def _find_target_plot(self) -> Optional[Tuple[int, int]]:
        """Ищет ближайшую незащищенную грядку"""
        if not self.npc.world.active_crops:
            return None
        px, py = self.npc.player.x, self.npc.player.y
        bx, by = self.npc.x, self.npc.y
        rad_sq = BIRD_PROTECTION_RADIUS ** 2

        best_dist = float('inf')
        best_crop = None

        for (cx, cy) in self.npc.world.active_crops:
            # Проверка на игрока рядом
            if (cx - px)**2 + (cy - py)**2 > rad_sq:
                # Считаем расстояние до птицы
                dist_to_bird = (cx - bx)**2 + (cy - by)**2
                if dist_to_bird < best_dist:
                    best_dist = dist_to_bird
                    best_crop = (cx, cy)
        return best_crop
    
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
        
