"""Система торговли (магазин)."""
from typing import Tuple, TYPE_CHECKING

from game.core.enums import ResourceType
from game.core.errors import Errors, Messages
from game.entities.systems.resource_storage import ResourceStorage
from game.config.recipes import ShopItem


class TradingSystem:
    """
    Система торговли (покупка/продажа).
    
    Отвечает за операции купли-продажи товаров.
    """

    def __init__(self, storage: ResourceStorage):
        self.storage = storage

    def can_buy(self, item: ShopItem) -> bool:
        """
        Проверить возможность покупки товара.
        
        Args:
            item: Товар для проверки
            
        Returns:
            True если можно купить
        """
        if not item.is_buyable():
            return False
            
        # Проверка монет
        if self.storage.coins < item.cost:
            return False

        # Проверка на уникальный предмет (мотыга)
        if item.resource == ResourceType.HOE and self.storage.has_hoe:
            return False

        if item.resource == ResourceType.HUMMER and self.storage.has_hummer:
            return False

        return True

    def can_sell(self, item: ShopItem) -> bool:
        """
        Проверить возможность продажи товара.

        Args:
            item: Товар для проверки

        Returns:
            True если можно продать
        """
        if not item.is_sellable():
            return False

        # Проверка наличия ресурса
        if item.resource == ResourceType.WOOD:
            return self.storage.wood >= item.amount
        elif item.resource == ResourceType.SEEDS:
            return self.storage.seeds >= item.amount

        return False

    def buy_item(self, item: ShopItem) -> Tuple[bool, str]:
        """
        Купить товар.

        Args:
            item: Товар для покупки

        Returns:
            (успех, сообщение)
        """
        if not item.is_buyable():
            return False, Errors.CANT_BUY

        if self.storage.coins < item.cost:
            return False, Errors.NOT_ENOUGH_COINS

        if item.resource == ResourceType.HOE and self.storage.has_hoe:
            return False, Errors.ALREADY_HAS_HOE
        
        if item.resource == ResourceType.HUMMER and self.storage.has_hummer:
            return False, Errors.ALREADY_HAS_HUMMER

        # Списываем монеты
        self.storage.coins -= item.cost

        # Добавляем товар
        if item.resource in (ResourceType.WOOD, ResourceType.SEEDS):
            self.storage.add_resource(item.resource, item.amount)
        elif item.resource == ResourceType.HOE:
            self.storage.set_tool(item.resource.value, True)
        elif item.resource == ResourceType.HUMMER:
            self.storage.set_tool(item.resource.value, True)

        return True, Messages.ITEM_BOUGHT.format(item.name)

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """
        Продать ресурс.

        Args:
            item: Товар для продажи

        Returns:
            (успех, сообщение)
        """
        if not item.is_sellable():
            return False, Errors.CANT_SELL

        if item.resource not in (ResourceType.WOOD, ResourceType.SEEDS):
            return False, f"{Errors.UNKNOWN_RESOURCE}: {item.resource.value}"

        # Проверка и списание ресурса
        success, msg = self.storage.remove_resource(item.resource, item.amount)
        if not success:
            return False, msg

        # Добавляем монеты
        self.storage.coins += item.price

        return True, Messages.RESOURCE_SOLD.format(
            item.amount, item.resource.value, item.price
        )
