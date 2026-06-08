"""Базовый класс NPC."""
import math
from game.core.fsm import FSM
from game.config.enums import CellType

class NPC:
    """
    Базовый класс для всех NPC
    """

    def __init__(self, x: int, y: int, texture_name: str):
        self._x = x
        self._y = y
        self.texture_name = texture_name
        self.fsm = FSM()

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y
    
    def add_states(self, states_dict: dict):
        for name, state in states_dict.items():
            self.fsm.add_state(name, state)

    def set_cell(self, x: int, y: int) -> None:
        self._x = x
        self._y = y

    def update(self) -> None:
        self.fsm.update()

    def push(self, dx: int, dy: int, world, npcs_map: dict) -> bool:
        new_x = self._x + dx
        new_y = self._y + dy

        if not world.is_valid_position(new_x, new_y):
            return False

        if world.get_cell(new_x, new_y) == CellType.STONE:
            return False

        blocking_npc = npcs_map.get((new_x, new_y))
        if blocking_npc is not None and blocking_npc is not self:
            if not blocking_npc.push(dx, dy, world, npcs_map):
                return False

        old_pos = (self._x, self._y)
        self.set_cell(new_x, new_y)
        if npcs_map.get(old_pos) is self:
            del npcs_map[old_pos]
        npcs_map[(new_x, new_y)] = self

        if self.fsm.has_state("sleep") and self.fsm.current_state_name == "sleep":
            return True

        if self.fsm.has_state("idle"):
            self.fsm.set_state("idle", duration=10)

        return True

    def distance_to(self, other) -> float:
        """
        Вычислить расстояние до другого объекта
        """
        ox, oy = other.x, other.y
        return math.hypot(self._x - ox, self._y - oy)