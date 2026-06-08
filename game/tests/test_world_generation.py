from game.config.settings import (
    BIRD_SPAWN,
    MERCHANT_SPAWN,
    PLAYER_SPAWN,
    SPAWN_SAFE_RADIUS,
    WORLD_HEIGHT_CELLS,
    WORLD_WIDTH_CELLS,
)
from game.config.enums import CellType
from game.world.world import World


class ConstantNoise:
    def __init__(self, tree_value: float, stone_value: float):
        self.tree_value = tree_value
        self.stone_value = stone_value

    def generate(self, x: float, y: float, **kwargs) -> float:
        if x >= 200:
            return self.stone_value
        return self.tree_value


def _spawn_zone_cells(spawn_point: tuple[int, int]) -> list[tuple[int, int]]:
    sx, sy = spawn_point
    cells = []
    for dy in range(-SPAWN_SAFE_RADIUS, SPAWN_SAFE_RADIUS + 1):
        for dx in range(-SPAWN_SAFE_RADIUS, SPAWN_SAFE_RADIUS + 1):
            cells.append((sx + dx, sy + dy))
    return cells


def test_generate_creates_grid_with_expected_dimensions(monkeypatch):
    monkeypatch.setattr("game.world.world.random.randint", lambda *_: 0)
    monkeypatch.setattr(
        "game.world.world.PerlinNoise",
        lambda seed: ConstantNoise(tree_value=0.0, stone_value=0.0),
    )

    world = World()

    assert world.rows == WORLD_HEIGHT_CELLS
    assert world.cols == WORLD_WIDTH_CELLS
    assert len(world._grid) == WORLD_HEIGHT_CELLS
    assert all(len(row) == WORLD_WIDTH_CELLS for row in world._grid)


def test_generate_initializes_only_valid_terrain_and_plant_age(monkeypatch):
    monkeypatch.setattr("game.world.world.random.randint", lambda *_: 0)
    monkeypatch.setattr(
        "game.world.world.PerlinNoise",
        lambda seed: ConstantNoise(tree_value=0.3, stone_value=0.1),
    )

    world = World()
    allowed_cells = {CellType.EMPTY, CellType.TREE, CellType.STONE}

    for x, y, cell in world.iter_cells():
        assert cell in allowed_cells
        assert world.get_plant_age(x, y) == -1

    assert world.active_crops == set()


def test_generate_stone_has_priority_over_tree(monkeypatch):
    monkeypatch.setattr("game.world.world.random.randint", lambda *_: 0)
    monkeypatch.setattr(
        "game.world.world.PerlinNoise",
        lambda seed: ConstantNoise(tree_value=0.9, stone_value=0.9),
    )

    world = World()

    for x, y, cell in world.iter_cells():
        if (x, y) in _spawn_zone_cells(PLAYER_SPAWN):
            continue
        if (x, y) in _spawn_zone_cells(MERCHANT_SPAWN):
            continue
        if (x, y) in _spawn_zone_cells(BIRD_SPAWN):
            continue
        assert cell == CellType.STONE


def test_generate_clears_spawn_zones(monkeypatch):
    monkeypatch.setattr("game.world.world.random.randint", lambda *_: 0)
    monkeypatch.setattr(
        "game.world.world.PerlinNoise",
        lambda seed: ConstantNoise(tree_value=0.9, stone_value=0.9),
    )

    world = World()

    for spawn_point in (PLAYER_SPAWN, MERCHANT_SPAWN, BIRD_SPAWN):
        for x, y in _spawn_zone_cells(spawn_point):
            assert world.get_cell(x, y) == CellType.EMPTY


def test_generate_is_reproducible_with_same_noise(monkeypatch):
    monkeypatch.setattr("game.world.world.random.randint", lambda *_: 123)

    def noise_factory(seed):
        return ConstantNoise(tree_value=0.3, stone_value=0.4)

    monkeypatch.setattr("game.world.world.PerlinNoise", noise_factory)

    first_world = World()
    second_world = World()

    first_grid = [row[:] for row in first_world._grid]
    second_grid = [row[:] for row in second_world._grid]

    assert first_grid == second_grid
