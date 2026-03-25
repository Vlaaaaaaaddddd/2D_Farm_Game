"""Рецепты крафта и товары магазина."""
from dataclasses import dataclass
from typing import Optional
from game.core.enums import CellType


@dataclass
class CraftRecipe:
    """Рецепт крафта."""
    name: str
    cost_wood: int
    cost_seeds: int
    key: str

    def can_craft(self, wood: int, seeds: int, has_item: bool = False) -> bool:
        """Проверка возможности крафта."""
        if has_item and self.key == "hoe":
            return False
        return wood >= self.cost_wood and seeds >= self.cost_seeds


@dataclass
class ShopItem:
    """Товар магазина."""
    name: str
    item_type: str  # "buy" или "sell"
    resource: str
    amount: int
    cost: int = 0  # Для покупки
    price: int = 0  # Для продажи

    def is_buyable(self) -> bool:
        return self.item_type == "buy"

    def is_sellable(self) -> bool:
        return self.item_type == "sell"

@dataclass
class BuildRecipe:
    """Рецепт строительства."""
    name: str
    cost_wood: int
    cost_seeds: int
    cell_type: CellType  # какой тип клетки создаётся

@dataclass
class PlantRecipe:
    """Рецепт посадки."""
    name: str
    cost_seeds: int
    cell_type: CellType


# КРАФТЫ
CRAFT_RECIPES = [
    CraftRecipe(name="Мотыга", cost_wood=3, cost_seeds=0, key="hoe"),
    CraftRecipe(name="Супер-семя", cost_wood=0, cost_seeds=5, key="super_seed"),
    CraftRecipe(name="Забор", cost_wood=2, cost_seeds=0, key="fence"),
]

# ТОВАРЫ В МАГАЗИНЕ
SHOP_ITEMS = [
    ShopItem(name="Семена (3 шт)", item_type="buy", resource="seeds", amount=3, cost=5),
    ShopItem(name="Дерево (2 шт)", item_type="buy", resource="wood", amount=2, cost=8),
    ShopItem(name="Мотыга", item_type="buy", resource="hoe", amount=1, cost=15),
    ShopItem(name="Продать дерево (1 шт)", item_type="sell", resource="wood", amount=1, price=3),
    ShopItem(name="Продать семена (1 шт)", item_type="sell", resource="seeds", amount=1, price=2),
]

# СТРОИТЕЛЬСТВА
BUILD_RECIPES = {
    CellType.FARM_PLOT: BuildRecipe(name="Грядка", cost_wood=2, cost_seeds=0, cell_type=CellType.FARM_PLOT),
}

# ПОСАДКИ
PLANT_RECIPES = {
    CellType.STAGE_1: PlantRecipe(name="Семя", cost_seeds=1, cell_type=CellType.STAGE_1),
}