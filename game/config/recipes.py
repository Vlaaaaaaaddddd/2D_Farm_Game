"""Рецепты крафта и товары магазина."""
from dataclasses import dataclass
from typing import Optional
from game.core.enums import CellType, ResourceType


@dataclass
class CraftRecipe:
    name: str
    cost_wood: int
    cost_seeds: int
    key: ResourceType 

    def can_craft(self, wood: int, seeds: int, has_item: bool = False) -> bool:
        if has_item and self.key == ResourceType.HOE:
            return False
        return wood >= self.cost_wood and seeds >= self.cost_seeds


@dataclass
class ShopItem:
    name: str
    item_type: str  # "buy" или "sell"
    resource: ResourceType 
    amount: int
    cost: int = 0  # Для покупки
    price: int = 0  # Для продажи

    def is_buyable(self) -> bool:
        return self.item_type == "buy"

    def is_sellable(self) -> bool:
        return self.item_type == "sell"

@dataclass
class BuildRecipe:
    name: str
    cost_wood: int
    cost_seeds: int
    cell_type: CellType  # какой тип клетки создаётся

@dataclass
class PlantRecipe:
    name: str
    cost_seeds: int
    cell_type: CellType

# ТОВАРЫ В МАГАЗИНЕ
SHOP_ITEMS = [
    ShopItem(name="Семена (3 шт)", item_type="buy", resource=ResourceType.SEEDS, amount=1000, cost=0),
    ShopItem(name="Дерево (2 шт)", item_type="buy", resource=ResourceType.WOOD, amount=1000, cost=0),
    ShopItem(name="Мотыга", item_type="buy", resource=ResourceType.HOE, amount=1, cost=0),
    ShopItem(name="Молоток", item_type="buy", resource=ResourceType.HUMMER, amount=1, cost=0),
    ShopItem(name="Продать дерево (1 шт)", item_type="sell", resource=ResourceType.WOOD, amount=1, price=3),
    ShopItem(name="Продать семена (1 шт)", item_type="sell", resource=ResourceType.SEEDS, amount=1, price=2),
]

# СТРОИТЕЛЬСТВА
BUILD_RECIPES = {
    CellType.FARM_PLOT: BuildRecipe(name="Грядка", cost_wood=3, cost_seeds=0, cell_type=CellType.FARM_PLOT),
    CellType.SCARECROW: BuildRecipe(name="Пугало", cost_wood=5, cost_seeds=3, cell_type=CellType.SCARECROW),
    CellType.FENCE: BuildRecipe(name="Забор", cost_wood=4, cost_seeds=0, cell_type=CellType.FENCE),

}

# ПОСАДКИ
PLANT_RECIPES = {
    CellType.STAGE_1: PlantRecipe(name="Семя", cost_seeds=1, cell_type=CellType.STAGE_1),
}