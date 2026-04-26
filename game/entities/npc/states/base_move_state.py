from typing import List, Tuple, Optional
from game.core.fsm.state import State

class BaseMoveState(State):
    """
    логика перемещения по пути
    """
    def __init__(self, npc, move_interval: int):
        self.npc = npc
        self.move_interval = move_interval
        self.path: List[Tuple[int, int]] = []
        self.path_index: int = 0
        self.move_timer: int = 0

    def reset_movement(self):
        self.path = []
        self.path_index = 0
        self.move_timer = 0

    def update_movement(self) -> bool:
        """
        Метод для продвижения нпс по пути
        Возвращает тру, если движение продолжается, и фолс, если путь закончен
        """
        if not self.path or self.path_index >= len(self.path):
            return False

        self.move_timer += 1
        if self.move_timer >= self.move_interval:
            self.move_timer = 0
            next_x, next_y = self.path[self.path_index]
            self.npc.set_cell(next_x, next_y)
            self.path_index += 1
            
            # Проверяем, не закончился ли путь после шага
            if self.path_index >= len(self.path):
                return False
        
        return True
        
    def move_to(self, target_pos: Tuple[int, int]):
        """Строит путь к цели и сбрасывает индексы."""
        self.path = self.npc.pathfinder.find_path((self.npc.x, self.npc.y), target_pos)
        self.path_index = 0