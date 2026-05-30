from game.core.enums import CellType
from game.core.pathfinding.astar import PathFinder


class DummyWorld:
    def __init__(self, grid: list[list[CellType]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows else 0

    def is_valid_position(self, x: int, y: int) -> bool:
        return 0 <= x < self.cols and 0 <= y < self.rows

    def get_cell(self, x: int, y: int):
        if not self.is_valid_position(x, y):
            return None
        return self.grid[y][x]


def test_find_path_returns_shortest_straight_line():
    world = DummyWorld(
        [
            [CellType.EMPTY, CellType.EMPTY, CellType.EMPTY],
            [CellType.EMPTY, CellType.EMPTY, CellType.EMPTY],
            [CellType.EMPTY, CellType.EMPTY, CellType.EMPTY],
        ]
    )
    finder = PathFinder(world)

    path = finder.find_path((0, 0), (2, 0))

    assert path == [(0, 0), (1, 0), (2, 0)]


def test_find_path_avoids_stone_obstacles():
    world = DummyWorld(
        [
            [CellType.EMPTY, CellType.STONE, CellType.EMPTY],
            [CellType.EMPTY, CellType.STONE, CellType.EMPTY],
            [CellType.EMPTY, CellType.EMPTY, CellType.EMPTY],
        ]
    )
    finder = PathFinder(world)

    path = finder.find_path((0, 0), (2, 0))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 0)
    assert (1, 0) not in path
    assert (1, 1) not in path


def test_find_path_returns_none_if_start_or_end_blocked():
    blocked_start_world = DummyWorld([[CellType.STONE, CellType.EMPTY]])
    blocked_end_world = DummyWorld([[CellType.EMPTY, CellType.STONE]])

    blocked_start_result = PathFinder(blocked_start_world).find_path((0, 0), (1, 0))
    blocked_end_result = PathFinder(blocked_end_world).find_path((0, 0), (1, 0))

    assert blocked_start_result is None
    assert blocked_end_result is None


def test_find_path_returns_none_when_goal_unreachable():
    world = DummyWorld(
        [
            [CellType.EMPTY, CellType.STONE, CellType.EMPTY],
            [CellType.STONE, CellType.STONE, CellType.STONE],
            [CellType.EMPTY, CellType.STONE, CellType.EMPTY],
        ]
    )
    finder = PathFinder(world)

    path = finder.find_path((0, 0), (2, 0))

    assert path is None
