"""Класс игрока."""
import random
from typing import Optional, Tuple

from game.core.enums import CellType
from game.config.settings import GROWTH_TIME, SEED_DROP_CHANCE
from game.config.recipes import BUILD_RECIPES, PLANT_RECIPES, CraftRecipe, ShopItem
from game.core.errors import Errors, Messages
from game.core.interfaces import IPushable, IWorld
from game.entities.systems.resource_storage import ResourceStorage
from game.entities.systems.crafting import CraftingSystem
from game.entities.systems.trading import TradingSystem


class Player:
    """
    Игрок с системами управления ресурсами.

    Использует композицию: делегирует задачи специализированным системам.
    """

    def __init__(self, x: int, y: int):
        self._x = x
        self._y = y

        self._storage = ResourceStorage()
        self.selected_building: Optional[CellType] = None
        self._trading = TradingSystem(self._storage)

    @property
    def x(self) -> int:
        """Позиция X"""
        return self._x

    @property
    def y(self) -> int:
        """Позиция Y"""
        return self._y

    @property
    def storage(self) -> ResourceStorage:
        """Хранилище ресурсов"""
        return self._storage

    @property
    def crafting(self) -> CraftingSystem:
        return self._crafting

    @property
    def trading(self) -> TradingSystem:
        return self._trading

    @property
    def has_hoe(self) -> bool:
        return self._storage.has_hoe

    @property
    def has_hummer(self) -> bool:
        return self._storage.has_hummer



    def craft(self, recipe: CraftRecipe) -> Tuple[bool, str]:
        """Скрафтить предмет (фасад для CraftingSystem)."""
        return self._crafting.craft(recipe)

    def buy_item(self, item: ShopItem) -> Tuple[bool, str]:
        """Купить товар (фасад для TradingSystem)."""
        return self._trading.buy_item(item)

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """Продать ресурс (фасад для TradingSystem)."""
        return self._trading.sell_resource(item)

    def can_craft(self, recipe: CraftRecipe) -> bool:
        """Проверить возможность крафта (фасад для CraftingSystem)."""
        return self._crafting.can_craft(recipe)

    def can_buy(self, item: ShopItem) -> bool:
        """Проверить возможность покупки (фасад для TradingSystem)."""
        return self._trading.can_buy(item)

    def can_sell(self, item: ShopItem) -> bool:
        """Проверить возможность продажи (фасад для TradingSystem)."""
        return self._trading.can_sell(item)

    def move(
        self,
        dx: int,
        dy: int,
        world: IWorld,
        blocking_npc: Optional[IPushable] = None,
    ) -> bool:
        """Перемещение игрока. Возвращает True если успешно."""
        new_x = self._x + dx
        new_y = self._y + dy

        if not world.is_valid_position(new_x, new_y):
            return False

        cell = world.get_cell(new_x, new_y)
        if cell == CellType.STONE:
            return False

        if blocking_npc and blocking_npc.x == new_x and blocking_npc.y == new_y:
            if not blocking_npc.push(dx, dy, world):
                    return False

        self._x = new_x
        self._y = new_y
        return True

    def chop_tree(self, world: IWorld) -> Tuple[bool, str]:
        """Срубить дерево. Возвращает (успех, сообщение)"""
        cell = world.get_cell(self._x, self._y)
        if cell != CellType.TREE:
            return False, Errors.NO_TREES

        world.set_cell(self._x, self._y, CellType.EMPTY)
        self._storage.wood += 1

        if random.random() < SEED_DROP_CHANCE:
            self._storage.seeds += 1
            return True, Messages.TREE_CHOPPED_WITH_SEEDS
        return True, Messages.TREE_CHOPPED

    def harvest_crop(self, world: IWorld) -> Tuple[bool, str]:
        """Собрать урожай. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self._x, self._y)
        if cell not in (CellType.PLANTED, CellType.STAGE_3):
            return False, Errors.NOTHING_HERE

        age = world.get_plant_age(self._x, self._y)
        if age < GROWTH_TIME:
            return False, Errors.NOT_MATURE

        world.set_cell(self._x, self._y, CellType.FARM_PLOT)
        world.reset_plant_age(self._x, self._y)

        self._storage.wood += 1
        harvested = random.randint(1, 3)
        self._storage.seeds += harvested

        if harvested > 1:
            return True, Messages.CROP_HARVESTED.format(harvested)
        return True, Messages.CROP_HARVESTED_SINGULAR.format(harvested)

    def place_building(self, world: IWorld) -> Tuple[bool, str]:
        """Установить выбранную постройку"""
        if not self.selected_building:
            return False, Errors.NO_BUILDING_SELECTED

        cell = world.get_cell(self._x, self._y)
        if cell != CellType.EMPTY:
            return False, Errors.CANT_BUILD_HERE

        recipe = BUILD_RECIPES[self.selected_building]

        if self.selected_building != CellType.FARM_PLOT and not self.has_hummer:
            return False, Errors.NO_HAMMER

        if self.selected_building == CellType.FARM_PLOT and not self.has_hoe:
            return False, Errors.NO_HOE

        if self._storage.wood < recipe.cost_wood:
            return False, f"{Errors.NOT_ENOUGH_WOOD} (нужно {recipe.cost_wood})"
        if self._storage.seeds < recipe.cost_seeds:
            return False, f"{Errors.NOT_ENOUGH_SEEDS} (нужно {recipe.cost_seeds})"

        world.set_cell(self._x, self._y, self.selected_building)
        self._storage.wood -= recipe.cost_wood
        self._storage.seeds -= recipe.cost_seeds
        return True, Messages.PLOT_BUILT.format(recipe.name)

    def plant_seed(self, world: IWorld) -> Tuple[bool, str]:
        """Посадить семя. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self._x, self._y)
        if cell != CellType.FARM_PLOT:
            return False, Errors.CANT_PLANT_HERE
        recipe = PLANT_RECIPES[CellType.STAGE_1]
        if self._storage.seeds < recipe.cost_seeds:
            return False, Errors.NOT_ENOUGH_SEEDS

        world.set_cell(self._x, self._y, CellType.STAGE_1)
        world.set_plant_age(self._x, self._y, 0)
        self._storage.seeds -= recipe.cost_seeds
        return True, Messages.SEED_PLANTED