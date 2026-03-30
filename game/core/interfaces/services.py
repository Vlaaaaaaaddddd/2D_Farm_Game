"""Интерфейсы для систем крафта и торговли."""
from __future__ import annotations
from typing import Tuple, Protocol, runtime_checkable, TYPE_CHECKING

if TYPE_CHECKING:
    from game.config.recipes import CraftRecipe, ShopItem


@runtime_checkable
class ICraftingService(Protocol):
    """
    Интерфейс сервиса крафта.
    """

    def can_craft(self, recipe: CraftRecipe) -> bool:
        """Проверить возможность крафта."""
        ...

    def craft(self, recipe: CraftRecipe) -> Tuple[bool, str]:
        """Скрафтить предмет."""
        ...


@runtime_checkable
class ITradingService(Protocol):
    """
    Интерфейс сервиса торговли.
    """

    def can_buy(self, item: ShopItem) -> bool:
        """Проверить возможность покупки."""
        ...

    def can_sell(self, item: ShopItem) -> bool:
        """Проверить возможность продажи."""
        ...

    def buy_item(self, item: ShopItem) -> Tuple[bool, str]:
        """Купить товар."""
        ...

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """Продать ресурс."""
        ...


@runtime_checkable
class IRecipeProvider(Protocol):
    """
    Интерфейс провайдера рецептов.
    
    Абстракция для получения рецептов без зависимости от конкретных данных.
    """

    def get_build_recipe(self, cell_type) -> CraftRecipe:
        """Получить рецепт строительства."""
        ...

    def get_plant_recipe(self, cell_type) -> CraftRecipe:
        """Получить рецепт посадки."""
        ...

    def get_craft_recipes(self) -> list[CraftRecipe]:
        """Получить все рецепты крафта."""
        ...

    def get_shop_items(self) -> list[ShopItem]:
        """Получить все товары магазина."""
        ...
