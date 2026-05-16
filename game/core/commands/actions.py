"""Команды действий игрока."""
from typing import Optional, Tuple

from game.core.commands.base import Command
from game.core.enums import CellType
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
        npcs: Optional[IPushable] = None,
    ):
        self.player = player
        self.world = world
        self.dx = dx
        self.dy = dy
        self.npcs = npcs

    def execute(self) -> Optional[Tuple[bool, str]]:
        target_x = self.player.x + self.dx
        target_y = self.player.y + self.dy
        blocking_npc = None
        for npc in self.npcs:
            if npc.x == target_x and npc.y == target_y:
                blocking_npc = npc
                break
        return self.player.move(self.dx, self.dy, self.world, blocking_npc)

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
    Команда основного действия (SPACE)
    Автоматически определяет действие на основе клетки под игроком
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

        return None
