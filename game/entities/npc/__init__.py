"""NPC: базовый класс, торговец, птица."""
from game.entities.npc.base import NPC
from game.entities.npc.merchant import Merchant
from game.entities.npc.merchant_group import MerchantGroup
from game.entities.npc.pest_bird import PestBird
from game.entities.npc.pest_bird_flock import PestBirdFlock

__all__ = [
    "NPC",
    "Merchant",
    "MerchantGroup",
    "PestBird",
    "PestBirdFlock",
]
