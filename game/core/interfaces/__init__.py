"""Экспорт всех интерфейсов."""
from game.core.interfaces.protocols import (
    IGridOccupant,
    IProtector,
    IPushable,
    IWorld,
    IStorage,
    IPlayer,
    IEventManager,
    IStateHandler,
)

__all__ = [
    "IGridOccupant",
    "IProtector",
    "IPushable",
    "IWorld",
    "IStorage",
    "IPlayer",
    "IEventManager",
    "IStateHandler",
]
