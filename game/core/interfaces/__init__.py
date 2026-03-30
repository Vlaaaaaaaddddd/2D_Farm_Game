"""Экспорт всех интерфейсов."""
from game.core.interfaces.protocols import (
    IWorld,
    IPlayer,
    IStorage,
    IEventManager,
    IStateHandler,
)
from game.core.interfaces.services import (
    ICraftingService,
    ITradingService,
    IRecipeProvider,
)

__all__ = [
    "IWorld",
    "IPlayer",
    "IStorage",
    "IEventManager",
    "IStateHandler",
    "ICraftingService",
    "ITradingService",
    "IRecipeProvider",
]
