import random
from game.core.fsm.state import State
from typing import Optional

class IdleState(State):
    """
    Состояние ожидания. 
    Используется для пауз между действиями или при ошибках поиска пути.
    """
    def __init__(self, npc, duration_range: tuple[int, int] = (30, 90), next_state: str = "walk"):
        self.npc = npc
        self.duration_range = duration_range
        self.next_state = next_state
        self.timer = 0
    
    def enter(self, **kwargs) -> None:
        # Если в kwargs передано конкретное время, используем его, иначе — рандом
        duration = kwargs.get("duration")
        if duration is not None:
            self.timer = duration
        else:
            self.timer = random.randint(*self.duration_range)
        
    def update(self) -> None:
        self.timer -= 1
        if self.timer <= 0:
            self.npc.fsm.set_state(self.next_state)
    
    def exit(self) -> None:
        self.timer = 0