"""Состояния торговца (FSM states)."""
from game.entities.npc.states.walk import WalkState
from game.entities.npc.states.sleep import SleepState

__all__ = [
    "WalkState",
    "SleepState",
]
