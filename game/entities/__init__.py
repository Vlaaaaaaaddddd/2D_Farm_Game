"""Сущности игры: игрок, ресурсы, системы."""
from game.entities.resources import ResourceStorage
from game.entities.crafting import CraftingSystem
from game.entities.trading import TradingSystem
from game.entities.player import Player

__all__ = [
    "ResourceStorage",
    "CraftingSystem",
    "TradingSystem",
    "Player",
]
