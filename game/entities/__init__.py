"""Сущности игры: игрок, ресурсы, системы."""
from game.entities.systems.resource_storage import ResourceStorage
from game.entities.systems.trading import TradingSystem
from game.entities.player import Player

__all__ = [
    "ResourceStorage",
    "TradingSystem",
    "Player",
]
