"""Команды действий игрока."""
from __future__ import annotations
from typing import Tuple, Optional, TYPE_CHECKING

from game.core.commands.base import Command
from game.core.enums import CellType
from game.config.recipes import BUILD_RECIPES, PLANT_RECIPES

if TYPE_CHECKING:
    from game.entities import Player
    from game.core.interfaces import IWorld


class MoveCommand(Command):
    """Команда перемещения игрока."""

    def __init__(self, player: Player, world: IWorld, dx: int, dy: int):
        self.player = player
        self.world = world
        self.dx = dx
        self.dy = dy

    def execute(self) -> Optional[Tuple[bool, str]]:
        success = self.player.move(self.dx, self.dy, self.world)
        return None


class ChopTreeCommand(Command):
    """Команда рубки дерева."""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.chop_tree(self.world)


class HarvestCropCommand(Command):
    """Команда сбора урожая."""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.harvest_crop(self.world)


class DigPlotCommand(Command):
    """Команда копки грядки."""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.dig_plot(self.world)


class PlantSeedCommand(Command):
    """Команда посадки семян."""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.plant_seed(self.world)


class ActionPrimaryCommand(Command):
    """
    Команда основного действия (SPACE).

    Автоматически определяет действие на основе клетки под игроком.
    """

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        cell = self.world.get_cell(self.player.x, self.player.y)

        if cell == CellType.TREE:
            return ChopTreeCommand(self.player, self.world).execute()
        elif cell in (CellType.PLANTED, CellType.STAGE_3):
            return HarvestCropCommand(self.player, self.world).execute()

        return None  # Нет доступного действия
