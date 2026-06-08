"""Состояния FSM торговца."""
from game.entities.npc.states.idle import IdleState
from game.entities.npc.states.sleep import SleepState
from game.entities.npc.states.walk import WalkState

__all__ = [
    "IdleState",
    "SleepState",
    "WalkState",
]
