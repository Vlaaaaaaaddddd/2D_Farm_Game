"""Состояния цыпочки"""
import random
from game.core.fsm.state import State
from game.core.enums import CellType
from game.config.settings import WIDTH_CELLS, HEIGHT_CELLS, BIRD_MOVE_INTERVAL
from typing import TYPE_CHECKING, List, Tuple, Optional

if TYPE_CHECKING:
    from game.entities.npc.pest_bird import PestBird

class WalkState(State):
    """
    Состояние: Торговец идёт по случайному маршруту
    """

    def __init__(self, bird: "PestBird"):
        """
        Инициализация.

        Args:
            bird: Ссылка на птицу
        """
        self.bird = bird
        self.path: List[Tuple[int, int]] = [] # Список точек пути
        self.path_index: int = 0 # Какой элемент path сейчас цель
        self.move_timer: int = 0
    
    def enter(self) -> None:
        """Выбор случайной точки"""
        self.path = []
        self.path_index = 0

        attempts = 0
        while attempts < 20:
            tx = random.randint(0, WIDTH_CELLS - 1)
            ty = random.randint(0, HEIGHT_CELLS - 1)
            if self.bird.world.get_cell(tx, ty) == CellType.EMPTY:
                start = (self.bird.x, self.bird.y)
                new_path = self.bird.pathfinder.find_path(start, (tx, ty))
                if new_path:
                    self.path = new_path
                    break
            attempts += 1

    def update(self) -> None:
        self.move_timer += 1
        if self.move_timer >= BIRD_MOVE_INTERVAL:
            self.move_timer = 0
            if self.path and self.path_index < len(self.path):
                next_x, next_y = self.path[self.path_index]
                self.bird.set_cell(next_x, next_y)
                self.path_index += 1
            else:
                self.enter()
            
    def exit(self) -> None:
        self.path = []
        self.path_index = 0

class AttackState(State):
    """Птица атакует грядку, когда игрок отошел"""
    def __init__(self, bird: "PestBird") -> None:
        self.bird = bird
        self.target_pos: Optional[Tuple[int, int]] = None
        self.path: List[Tuple[int, int]] = []
        self.path_index: int = 0
        self.move_timer: int = 0

    def set_target(self, x: int, y: int):
        """Установить грядку, в кторую целимся"""
        self.target_pos = (x, y)
    
    def enter(self) -> None:
        """строим путь к цели"""
        if self.target_pos:
            start = (self.bird.x, self.bird.y)
            self.path = self.bird.pathfinder.find_path(start, self.target_pos)
            self.path_index = 0

    def update(self) -> None:
        if  not self.path:
            return
            
        self.move_timer += 1
        if self.move_timer >= BIRD_MOVE_INTERVAL:
            self.move_timer = 0
            if self.path and self.path_index < len(self.path):
                #Идем к грядке
                next_x, next_y = self.path[self.path_index]
                self.bird.set_cell(next_x, next_y)
                self.path_index += 1
            else:
                #Дошли, уничтожаем
                tx, ty = self.target_pos
                self.bird.world.set_cell(tx, ty, CellType.FARM_PLOT)
                self.bird.world.reset_plant_age(tx, ty)
                self.bird.fsm.set_state("walk")

    def exit(self) -> None:
        """Очистка целей при выходе из атаки"""
        self.target_pos = None
        self.path = []
        
