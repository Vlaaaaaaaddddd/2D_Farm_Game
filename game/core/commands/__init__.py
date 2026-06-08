"""Команды для управления действиями."""
from game.core.commands.base import Command
from game.core.commands.registry import CommandRegistry
from game.core.commands.actions import (
    MoveCommand,
    PlaceBuildingCommand,
    DestroyBuildingCommand,
    PlantSeedCommand,
    ActionPrimaryCommand,
)

__all__ = [
    "Command",
    "CommandRegistry",
    "MoveCommand",
    "PlaceBuildingCommand",
    "DestroyBuildingCommand",
    "PlantSeedCommand",
    "ActionPrimaryCommand",
]
