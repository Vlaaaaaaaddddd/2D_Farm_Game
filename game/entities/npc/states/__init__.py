"""Состояния FSM NPC (торговец и птица)."""
from game.entities.npc.states.bird_states import BirdAttackState, BirdWalkState
from game.entities.npc.states.idle import IdleState
from game.entities.npc.states.sleep import SleepState
from game.entities.npc.states.walk import MerchantWalkState

__all__ = [
    "IdleState",
    "SleepState",
    "MerchantWalkState",
    "BirdWalkState",
    "BirdAttackState",
]
