"""Игровой мир с генерацией и обновлением объектов."""
from __future__ import annotations
import random
from typing import Optional
from game.core.enums import (
    CellType, HEIGHT_CELLS, WIDTH_CELLS,
    GROWTH_TIME, STAGE_2_AGE, STAGE_3_AGE,
    FOREST_SPREAD_CHANCE, FOREST_SPREAD_INTERVAL, RANDOM_TREE_CHANCE,
    TREE_SPAWN_CHANCE, STONE_SPAWN_CHANCE, FOREST_SPREAD_RANGE,
)


class World:
    """Игровой мир с клетками и растениями."""

    def __init__(self):
        self._rows = HEIGHT_CELLS
        self._cols = WIDTH_CELLS
        self._grid: list[list[CellType]] = []
        self._plant_age: list[list[int]] = []
        self.generate()

    @property
    def rows(self) -> int:
        return self._rows

    @property
    def cols(self) -> int:
        return self._cols

    @property
    def GROWTH_TIME(self) -> int:
        return GROWTH_TIME

    def generate(self) -> None:
        """Генерация начального мира."""
        self._grid = []
        self._plant_age = []

        for y in range(self._rows):
            row = []
            age_row = []
            for x in range(self._cols):
                r = random.random()
                if r < TREE_SPAWN_CHANCE:
                    row.append(CellType.TREE)
                elif r < STONE_SPAWN_CHANCE:
                    row.append(CellType.STONE)
                else:
                    row.append(CellType.EMPTY)
                age_row.append(-1)
            self._grid.append(row)
            self._plant_age.append(age_row)

    def is_valid_position(self, x: int, y: int) -> bool:
        """Проверка корректности позиции."""
        return 0 <= x < self._cols and 0 <= y < self._rows

    def get_cell(self, x: int, y: int) -> Optional[CellType]:
        """Получить тип клетки."""
        if self.is_valid_position(x, y):
            return self._grid[y][x]
        return None

    def set_cell(self, x: int, y: int, cell_type: CellType) -> bool:
        """Установить тип клетки."""
        if self.is_valid_position(x, y):
            self._grid[y][x] = cell_type
            return True
        return False

    def get_plant_age(self, x: int, y: int) -> int:
        """Получить возраст растения."""
        if self.is_valid_position(x, y):
            return self._plant_age[y][x]
        return -1

    def set_plant_age(self, x: int, y: int, age: int) -> None:
        """Установить возраст растения."""
        if self.is_valid_position(x, y):
            self._plant_age[y][x] = age

    def reset_plant_age(self, x: int, y: int) -> None:
        """Сбросить возраст растения."""
        self.set_plant_age(x, y, -1)

    def update_plants(self) -> None:
        """Обновить растения: рост и стадии."""
        for y in range(self._rows):
            for x in range(self._cols):
                cell = self._grid[y][x]
                if cell in (CellType.STAGE_1, CellType.STAGE_2, CellType.STAGE_3, CellType.PLANTED):
                    self._plant_age[y][x] += 1
                    age = self._plant_age[y][x]

                    if age >= STAGE_2_AGE and cell == CellType.STAGE_1:
                        self._grid[y][x] = CellType.STAGE_2
                    elif age >= STAGE_3_AGE and cell == CellType.STAGE_2:
                        self._grid[y][x] = CellType.STAGE_3
                    elif age >= GROWTH_TIME and cell in (CellType.STAGE_3, CellType.PLANTED):
                        self._grid[y][x] = CellType.PLANTED

    def spread_forest(self, chance: float = FOREST_SPREAD_CHANCE) -> None:
        """Распространение деревьев от существующих."""
        new_trees = []
        for y in range(self._rows):
            for x in range(self._cols):
                if self._grid[y][x] == CellType.TREE:
                    if random.random() < chance:
                        neighbors = [
                            (x + FOREST_SPREAD_RANGE, y),
                            (x - FOREST_SPREAD_RANGE, y),
                            (x, y + FOREST_SPREAD_RANGE),
                            (x, y - FOREST_SPREAD_RANGE)
                        ]
                        random.shuffle(neighbors)
                        for nx, ny in neighbors:
                            if (self.is_valid_position(nx, ny) and
                                    self._grid[ny][nx] == CellType.EMPTY):
                                new_trees.append((nx, ny))
                                break
        for x, y in new_trees:
            self._grid[y][x] = CellType.TREE

    def random_spawn(self, chance: float = RANDOM_TREE_CHANCE) -> None:
        """Случайное появление нового дерева."""
        if random.random() < chance:
            x = random.randint(0, self._cols - 1)
            y = random.randint(0, self._rows - 1)
            if self._grid[y][x] == CellType.EMPTY:
                self._grid[y][x] = CellType.TREE

    def iter_cells(self):
        """Итератор по всем клеткам мира."""
        for y in range(self._rows):
            for x in range(self._cols):
                yield x, y, self._grid[y][x]
