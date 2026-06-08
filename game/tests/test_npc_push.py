from unittest.mock import MagicMock

from game.config.enums import CellType
from game.entities.npc.base import NPC


def _world(cells: dict[tuple[int, int], CellType], cols: int = 5, rows: int = 5):
    world = MagicMock()
    world.cols = cols
    world.rows = rows
    world.is_valid_position = lambda x, y: 0 <= x < cols and 0 <= y < rows
    world.get_cell = lambda x, y: cells.get((x, y), CellType.EMPTY)
    return world


def test_npc_push_moves_into_empty_cell():
    npc = NPC(1, 1, "bird")
    npcs_map = {(1, 1): npc}
    world = _world({})

    assert npc.push(1, 0, world, npcs_map) is True
    assert npc.x == 2 and npc.y == 1
    assert npcs_map == {(2, 1): npc}


def test_npc_push_fails_on_stone():
    npc = NPC(1, 1, "bird")
    npcs_map = {(1, 1): npc}
    world = _world({(2, 1): CellType.STONE})

    assert npc.push(1, 0, world, npcs_map) is False
    assert npc.x == 1 and npc.y == 1
    assert npcs_map == {(1, 1): npc}


def test_npc_push_chain_moves_both_npcs():
    first = NPC(1, 1, "merchant")
    second = NPC(2, 1, "bird")
    npcs_map = {(1, 1): first, (2, 1): second}
    world = _world({})

    assert first.push(1, 0, world, npcs_map) is True
    assert first.x == 2 and first.y == 1
    assert second.x == 3 and second.y == 1
    assert npcs_map == {(2, 1): first, (3, 1): second}


def test_npc_push_chain_fails_when_blocked():
    first = NPC(1, 1, "merchant")
    second = NPC(2, 1, "bird")
    npcs_map = {(1, 1): first, (2, 1): second}
    world = _world({(3, 1): CellType.STONE})

    assert first.push(1, 0, world, npcs_map) is False
    assert first.x == 1 and second.x == 2
    assert npcs_map == {(1, 1): first, (2, 1): second}
