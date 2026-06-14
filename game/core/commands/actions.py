"""Команды действий игрока."""
from typing import Optional, Tuple

from game.core.commands.base import Command
from game.config.enums import CellType
from game.core.interfaces import IWorld
from game.entities import Player

_CROP_CELLS = (
    CellType.FARM_PLOT,
    CellType.STAGE_1,
    CellType.STAGE_2,
    CellType.STAGE_3,
    CellType.MATURE,
)


class PlayerWorldCommand(Command):
    """Базовая команда"""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world


class MoveCommand(Command):
    """Команда перемещения игрока"""

    def __init__(
        self,
        player: Player,
        world: IWorld,
        dx: int,
        dy: int,
        npcs: list | None = None,
    ):
        self.player = player
        self.world = world
        self.dx = dx
        self.dy = dy
        self.npcs = npcs or []

    def execute(self) -> Optional[Tuple[bool, str]]:
        npcs_map = {(npc.x, npc.y): npc for npc in self.npcs}
        self.player.move(self.dx, self.dy, self.world, npcs_map)
        return None


class PlaceBuildingCommand(PlayerWorldCommand):
    """Строительство"""
    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.place_building(self.world)


class DestroyBuildingCommand(PlayerWorldCommand):
    """Убрать постройку"""
    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.destroy_building(self.world)


class PlantSeedCommand(PlayerWorldCommand):
    """Посадка семян"""
    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.plant_seed(self.world)


class ActionPrimaryCommand(PlayerWorldCommand):
    """Основное действие (пробел)"""
    def execute(self) -> Optional[Tuple[bool, str]]:
        cell = self.world.get_cell(self.player.x, self.player.y)

        if cell == CellType.TREE:
            return self.player.chop_tree(self.world)
        if cell in _CROP_CELLS:
            return self.player.harvest_crop(self.world)

        return None
