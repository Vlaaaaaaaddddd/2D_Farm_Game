"""Игровой мир с генерацией и обновлением объектов."""
import random
from typing import Optional
from game.config.enums import CellType
from game.core.perlin_noise import PerlinNoise
from game.entities.buildings.scarecrow import Scarecrow
from game.config.settings import (
    WORLD_WIDTH_CELLS, WORLD_HEIGHT_CELLS,
    GROWTH_TIME, STAGE_2_AGE, STAGE_3_AGE,
    FOREST_SPREAD_CHANCE, RANDOM_TREE_CHANCE,
    FOREST_SPREAD_RANGE, SPAWN_SAFE_RADIUS,
    MERCHANT_SPAWNS, PLAYER_SPAWN, BIRD_SPAWNS, NOISE_SCALE, NOISE_OCTAVES, NOISE_PERSISTENCE, NOISE_LACUNARITY,
    THRESHOLD_STONE, THRESHOLD_TREE
)


class World:
    """Игровой мир с клетками и растениями"""

    def __init__(self, generate_new: bool = True):
        self._rows = WORLD_HEIGHT_CELLS
        self._cols = WORLD_WIDTH_CELLS
        self._grid: list[list[CellType]] = []
        self._plant_age: list[list[int]] = []
        self.active_crops = set()  # Активные грядки
        self.protectors = []  # Защитники грядок
        if generate_new:
            self.generate()

    def to_dict(self) -> dict:
        """Сохранить"""
        return {
            "grid": [[cell.name for cell in row] for row in self._grid],
            "plant_age": self._plant_age,
            "active_crops": [list(pos) for pos in self.active_crops]
        }
    
    def from_dict(self, data: dict) -> None:
        """Загрузить"""
        self._grid = [[CellType[cell_name] for cell_name in row] for row in data["grid"]]
        self._plant_age = data["plant_age"]
        self.active_crops = {tuple(pos) for pos in data.get("active_crops", [])}
        self._restore_scarecrow_protectors()

    def _restore_scarecrow_protectors(self) -> None:
        """Восстановить пугал"""
        self.protectors = [
            protector for protector in self.protectors
            if not isinstance(protector, Scarecrow)
        ]
        for x, y, cell in self.iter_cells():
            if cell == CellType.SCARECROW:
                self.register_protector(Scarecrow(x, y))

    @property
    def rows(self) -> int:
        return self._rows

    @property
    def cols(self) -> int:
        return self._cols

    def generate(self) -> None:
        """Генерация начального мира, шум Перлина"""
        self._grid = []
        self._plant_age = []
        self.active_crops.clear()

        noise_gen = PerlinNoise()

        for y in range(self._rows):
            row = []
            age_row = []
            for x in range(self._cols):

                # Координаты для карты деревьев
                nx_tree = x / NOISE_SCALE
                ny_tree = y / NOISE_SCALE

                # Координы для карты камня. Сдвигаем, чтобы получить новый рисунок
                nx_stone = (x + 1000) / NOISE_SCALE
                ny_stone = (y + 1000) / NOISE_SCALE
                
                tree_noise = noise_gen.generate(
                    nx_tree, ny_tree, 
                    octaves=NOISE_OCTAVES, 
                    persistence=NOISE_PERSISTENCE, 
                    lacunarity=NOISE_LACUNARITY
                )

                stone_noise = noise_gen.generate(
                    nx_stone, ny_stone, 
                    octaves=NOISE_OCTAVES, 
                    persistence=NOISE_PERSISTENCE, 
                    lacunarity=NOISE_LACUNARITY
                )

                # Универсальная система порогов 
                if stone_noise > THRESHOLD_STONE:
                    row.append(CellType.STONE)
                elif tree_noise > THRESHOLD_TREE:
                    row.append(CellType.TREE)
                else:
                    row.append(CellType.EMPTY)
                    
                age_row.append(-1)
                
            self._grid.append(row)
            self._plant_age.append(age_row)

        # Очистить зону вокруг точек спавна (чтобы не застрять в сгенерированной скале)
        self._clear_all_spawn_zones()

    def _clear_area(self, center_x: int, center_y: int, radius: int) -> None:
        """Очищает зону вокруг указанных координат"""
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                nx, ny = center_x + dx, center_y + dy
                if self.is_valid_position(nx, ny):
                    if self._grid[ny][nx] in (CellType.STONE, CellType.TREE):
                        self._grid[ny][nx] = CellType.EMPTY


    def _clear_all_spawn_zones(self) -> None:
        """Очищает зоны вокруг точек спавна"""
        # Собираем все точки, которые нужно очистить
        spawn_points = [
            PLAYER_SPAWN,
            *MERCHANT_SPAWNS,
            *BIRD_SPAWNS,
        ]

        for point in spawn_points:
            if point:  
                sx, sy = point
                self._clear_area(sx, sy, SPAWN_SAFE_RADIUS)

    def is_valid_position(self, x: int, y: int) -> bool:
        """Проверка корректности позиции"""
        return 0 <= x < self._cols and 0 <= y < self._rows

    def register_protector(self, protector) -> None:
        """Добавить защитника грядок"""
        self.protectors.append(protector)
    
    def is_area_protected(self, x: int, y: int, default_radius: int) -> bool:
        """Проверяет, находится ли точка под защитой"""
        for protector in self.protectors:
            # Поддерживаем оба варианта: protection_radius (желательно) и radius (исторически)
            r = getattr(protector, "protection_radius", None)
            if r is None:
                r = getattr(protector, "radius", default_radius)
            if (x - protector.x) ** 2 + (y - protector.y) ** 2 <= r ** 2:
                return True
        return False

    def get_cell(self, x: int, y: int) -> Optional[CellType]:
        """Получить тип клетки"""
        if self.is_valid_position(x, y):
            return self._grid[y][x]
        return None

    def set_cell(self, x: int, y: int, cell_type: CellType) -> bool:
        """Установить тип клетки"""
        if not self.is_valid_position(x, y):
            return False
        
        old_cell = self._grid[y][x]

        # Это реестр грядок. Реализован для оптимизации птицы
        # чтобы не проверять каждый раз, является ли клетка засаженной грядкой
        crop_types = (CellType.STAGE_1, CellType.STAGE_2, CellType.STAGE_3, CellType.MATURE)
        
        is_old_crop = old_cell in crop_types
        is_new_crop = cell_type in crop_types

        if is_new_crop:
            self.active_crops.add((x, y))
        elif is_old_crop:
            self.active_crops.discard((x, y))

        # Пугало 
        if cell_type == CellType.SCARECROW and old_cell != CellType.SCARECROW:
            self.register_protector(Scarecrow(x, y))
        elif old_cell == CellType.SCARECROW and cell_type != CellType.SCARECROW:
            # Если убрали пугало, то убираем защиту
            self.protectors = [
                p for p in self.protectors
                if not (isinstance(p, Scarecrow) and p.x == x and p.y == y)
            ]

        self._grid[y][x] = cell_type
        return True

    def get_plant_age(self, x: int, y: int) -> int:
        if self.is_valid_position(x, y):
            return self._plant_age[y][x]
        return -1

    def set_plant_age(self, x: int, y: int, age: int) -> None:
        if self.is_valid_position(x, y):
            self._plant_age[y][x] = age

    def reset_plant_age(self, x: int, y: int) -> None:
        self.set_plant_age(x, y, -1)
    
    def destroy_crop(self, x: int, y: int) -> None:
        """Уничтожить урожай"""
        self.set_cell(x, y, CellType.FARM_PLOT)
        self.reset_plant_age(x, y)
    
    def clear_cell(self, x: int, y: int) -> None:
        self.set_cell(x, y, CellType.EMPTY)
        self.reset_plant_age(x, y)
            

    def update_plants(self, growth_modifier: float = 1.0) -> None:
        """Обновить растения"""
        for x, y in list(self.active_crops):
            self._plant_age[y][x] += 1 * growth_modifier
            current_age = self._plant_age[y][x]
            if current_age >= GROWTH_TIME:
                if self._grid[y][x] != CellType.MATURE:
                    self.set_cell(x, y, CellType.MATURE)
            elif current_age >= STAGE_3_AGE:
                if self._grid[y][x] != CellType.STAGE_3:
                    self.set_cell(x, y, CellType.STAGE_3)
            elif current_age >= STAGE_2_AGE:
                if self._grid[y][x] != CellType.STAGE_2:
                    self.set_cell(x, y, CellType.STAGE_2)

    def spread_forest(self, chance: float = FOREST_SPREAD_CHANCE) -> None:
        """Распространение деревьев от существующих"""
        new_trees = set()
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
                                new_trees.add((nx, ny))
                                break
        for x, y in new_trees:
            self.set_cell(x, y, CellType.TREE)

    def random_spawn(self, chance: float = RANDOM_TREE_CHANCE) -> None:
        """Случайное появление нового дерева"""
        if random.random() < chance:
            x = random.randint(0, self._cols - 1)
            y = random.randint(0, self._rows - 1)
            if self._grid[y][x] == CellType.EMPTY:
                self.set_cell(x, y, CellType.TREE)

    def iter_cells(self):
        """Итератор по всем клеткам мира"""
        for y in range(self._rows):
            for x in range(self._cols):
                yield x, y, self._grid[y][x]

    
