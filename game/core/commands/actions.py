"""Команды действий игрока."""
from typing import Callable, Optional, Tuple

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


class _PlayerActionCommand(PlayerWorldCommand):
    """Делегирует действие игроку"""

    _action: Callable

    def execute(self) -> Optional[Tuple[bool, str]]:
        return self._action(self.player, self.world)


class PlaceBuildingCommand(_PlayerActionCommand):
    """Строительство"""

    _action = Player.place_building


class DestroyBuildingCommand(_PlayerActionCommand):
    """Убрать постройку"""

    _action = Player.destroy_building


class PlantSeedCommand(_PlayerActionCommand):
    """Посадка семян"""

    _action = Player.plant_seed


class ActionPrimaryCommand(PlayerWorldCommand):
    """Основное действие (пробел)"""

    def execute(self) -> Optional[Tuple[bool, str]]:
        cell = self.world.get_cell(self.player.x, self.player.y)

        if cell == CellType.TREE:
            return self.player.chop_tree(self.world)
        if cell in _CROP_CELLS:
            return self.player.harvest_crop(self.world)

        return None
