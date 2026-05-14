"""Состояния торговца (FSM states)."""
from game.entities.npc.states.walk import WalkState
from game.entities.npc.states.sleep import SleepState
from game.entities.npc.states.idle import IdleState

__all__ = [
    "WalkState",
    "SleepState",
]
