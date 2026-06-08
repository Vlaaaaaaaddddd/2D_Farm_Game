"""Команды действий игрока."""
from typing import Optional, Tuple

from game.core.commands.base import Command
from game.config.enums import CellType
from game.core.interfaces import IPushable, IWorld
from game.entities import Player


class MoveCommand(Command):
    """Команда перемещения игрока."""

    def __init__(
        self,
        player: Player,
        world: IWorld,
        dx: int,
        dy: int,
        npcs: list = None,
    ):
        self.player = player
        self.world = world
        self.dx = dx
        self.dy = dy
        self.npcs = npcs

    def execute(self) -> bool:
        npcs_map = {(npc.x, npc.y): npc for npc in self.npcs}
        return self.player.move(self.dx, self.dy, self.world, npcs_map)

class ChopTreeCommand(Command):
    """Рубка дерева"""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.chop_tree(self.world)


class HarvestCropCommand(Command):
    """Сбор урожая"""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.harvest_crop(self.world)


class PlaceBuildingCommand(Command):
    """Строительство"""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.place_building(self.world)

class DestroyBuildingCommand(Command):
    """Убрать постройку"""
    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world
    
    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.destroy_building(self.world)


class PlantSeedCommand(Command):
    """Команда посадки семян"""

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self.player.plant_seed(self.world)


class ActionPrimaryCommand(Command):
    """
    Команда основного действия (пробел)
    Автоматически определяет действие на основе клетки под игроком
    """

    def __init__(self, player: Player, world: IWorld):
        self.player = player
        self.world = world

    def execute(self) -> Optional[Tuple[bool, str]]:
        cell = self.world.get_cell(self.player.x, self.player.y)

        if cell == CellType.TREE:
            return ChopTreeCommand(self.player, self.world).execute()
        crop_cells = (CellType.FARM_PLOT, CellType.STAGE_1, CellType.STAGE_2, CellType.STAGE_3, CellType.MATURE)
        if cell in crop_cells:
            return HarvestCropCommand(self.player, self.world).execute()

        return None
