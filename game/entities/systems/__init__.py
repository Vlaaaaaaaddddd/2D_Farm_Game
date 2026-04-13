"""Игровые системы: ресурсы, крафт, торговля."""
from game.entities.systems.resource_storage import ResourceStorage
from game.entities.systems.crafting import CraftingSystem
from game.entities.systems.trading import TradingSystem

__all__ = ["ResourceStorage", "CraftingSystem", "TradingSystem"]
