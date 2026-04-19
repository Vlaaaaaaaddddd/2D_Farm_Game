"""Экспорт всех интерфейсов."""
from game.core.interfaces.protocols import (
    IGridOccupant,
    IWorld,
    IStorage,
    IPlayer,
    IEventManager,
    IStateHandler,
)

__all__ = [
    "IGridOccupant",
    "IWorld",
    "IStorage",
    "IPlayer",
    "IEventManager",
    "IStateHandler",
]
