"""Экспорт всех интерфейсов."""
from game.core.interfaces.protocols import (
    IWorld,
    IPlayer,
    IStorage,
    IEventManager,
    IStateHandler,
)

__all__ = [
    "IWorld",
    "IPlayer",
    "IStorage",
    "IEventManager",
    "IStateHandler",
]
