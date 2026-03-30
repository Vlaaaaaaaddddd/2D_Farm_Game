"""Класс игрока."""
from __future__ import annotations
import random
from typing import Tuple, Optional, TYPE_CHECKING

from game.core.enums import CellType
from game.config.recipes import BUILD_RECIPES, PLANT_RECIPES
from game.entities.resources import ResourceStorage
from game.entities.crafting import CraftingSystem
from game.entities.trading import TradingSystem

if TYPE_CHECKING:
    from game.core.interfaces import IWorld


class Player:
    """
    Игрок с системами управления ресурсами.

    Использует композицию: делегирует задачи специализированным системам.
    """

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

        # Компоненты (разделение ответственности)
        self.storage = ResourceStorage()
        self.crafting = CraftingSystem(self.storage)
        self.trading = TradingSystem(self.storage)

    @property
    def has_hoe(self) -> bool:
        """Проверить наличие мотыги."""
        return self.storage.has_hoe

    def move(self, dx: int, dy: int, world: IWorld) -> bool:
        """Перемещение игрока. Возвращает True если успешно."""
        new_x = self.x + dx
        new_y = self.y + dy

        if not world.is_valid_position(new_x, new_y):
            return False

        cell = world.get_cell(new_x, new_y)
        if cell == CellType.STONE:
            return False

        self.x = new_x
        self.y = new_y
        return True

    def chop_tree(self, world: IWorld) -> Tuple[bool, str]:
        """Срубить дерево. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell != CellType.TREE:
            return False, "Здесь нет дерева"

        world.set_cell(self.x, self.y, CellType.EMPTY)
        self.storage.wood += 1

        if random.random() < 0.5:
            self.storage.seeds += 1
            return True, "Срублено дерево + найдены семена!"
        return True, "Срублено дерево"

    def harvest_crop(self, world: IWorld) -> Tuple[bool, str]:
        """Собрать урожай. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell not in (CellType.PLANTED, CellType.STAGE_3):
            return False, "Здесь нечего собирать"

        age = world.get_plant_age(self.x, self.y)
        if age < world.GROWTH_TIME:
            return False, "Растение ещё не созрело"

        world.set_cell(self.x, self.y, CellType.FARM_PLOT)
        world.reset_plant_age(self.x, self.y)

        self.storage.wood += 1
        harvested = random.randint(1, 3)
        self.storage.seeds += harvested

        if harvested > 1:
            return True, f"Собрано {harvested} семян и 1 дерево"
        return True, f"Собрано {harvested} семя и 1 дерево"

    def dig_plot(self, world: IWorld) -> Tuple[bool, str]:
        """Вскопать грядку. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        recipe = BUILD_RECIPES[CellType.FARM_PLOT]
        if cell != CellType.EMPTY:
            return False, "Место не подходит для грядки"

        if not self.has_hoe:
            return False, "Нужна мотыга (TAB - крафт)"

        if self.storage.wood < recipe.cost_wood:
            return False, f"Недостаточно дерева (нужно {recipe.cost_wood})"

        world.set_cell(self.x, self.y, CellType.FARM_PLOT)
        self.storage.wood -= recipe.cost_wood
        return True, f"{recipe.name} построена!"

    def plant_seed(self, world: IWorld) -> Tuple[bool, str]:
        """Посадить семя. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell != CellType.FARM_PLOT:
            return False, "Сажать можно только в грядку"
        recipe = PLANT_RECIPES[CellType.STAGE_1]
        if self.storage.seeds < recipe.cost_seeds:
            return False, "Нет семян"

        world.set_cell(self.x, self.y, CellType.STAGE_1)
        world.set_plant_age(self.x, self.y, 0)
        self.storage.seeds -= recipe.cost_seeds
        return True, "Семя посажено"