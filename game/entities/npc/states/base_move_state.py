from typing import List, Tuple, Optional
from game.core.fsm import State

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
        
    def move_to(self, target_pos: Tuple[int, int]):
        """Строит путь к цели и сбрасывает индексы."""
        self.path = self.npc.pathfinder.find_path((self.npc.x, self.npc.y), target_pos) or []
        self.path_index = 0
        return bool(self.path)

    def update(self) -> None:
        if not self.path or self.path_index >= len(self.path):
            self.on_path_end()
            return

        self.move_timer += 1 * self.npc.weather_system.speed_modifier
        if self.move_timer >= self.move_interval:
            self.move_timer = 0
            next_x, next_y = self.path[self.path_index]
            self.npc.last_dx = next_x - self.npc.x
            self.npc.last_dy = next_y - self.npc.y
            self.npc.set_cell(next_x, next_y)
            self.path_index += 1

            self.on_step()

            #Защита от зависания при быстрой смене состояний
            if self.npc.fsm.current_state is not self:
                return

            if self.path_index >= len(self.path):
                self.on_path_end()
                
    def on_step(self) -> None:
        """Вызывается каждый раз, когда NPC перемещается на новую клетку"""
        pass
        
    def on_path_end(self) -> None:
        """Вызывается, когда путь полностью пройден или отсутствует"""
        pass