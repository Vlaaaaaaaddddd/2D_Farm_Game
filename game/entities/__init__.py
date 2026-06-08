"""Сущности игры: игрок, ресурсы, системы."""
from game.entities.player import Player
from game.entities.systems import ResourceStorage, TradingSystem

__all__ = [
    "Player",
    "ResourceStorage",
    "TradingSystem",
]
