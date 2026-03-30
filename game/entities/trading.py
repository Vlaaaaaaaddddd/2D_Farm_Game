"""Система торговли (магазин)."""
from __future__ import annotations
from typing import Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from game.entities.resources import ResourceStorage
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
        if item.resource == "hoe" and self.storage.has_hoe:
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
        if item.resource == "wood":
            return self.storage.wood >= item.amount
        elif item.resource == "seeds":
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
            return False, "Этот товар нельзя купить"

        if self.storage.coins < item.cost:
            return False, "Недостаточно монет"

        if item.resource == "hoe" and self.storage.has_hoe:
            return False, "У вас уже есть мотыга"

        # Списываем монеты
        self.storage.coins -= item.cost

        # Добавляем товар
        if item.resource in ("wood", "seeds"):
            self.storage.add_resource(item.resource, item.amount)
        elif item.resource == "hoe":
            self.storage.set_tool("hoe", True)

        return True, f"Куплено: {item.name}"

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """
        Продать ресурс.
        
        Args:
            item: Товар для продажи
            
        Returns:
            (успех, сообщение)
        """
        if not item.is_sellable():
            return False, "Этот товар нельзя продать"

        if item.resource not in ("wood", "seeds"):
            return False, "Неизвестный ресурс"

        # Проверка и списание ресурса
        success, msg = self.storage.remove_resource(item.resource, item.amount)
        if not success:
            return False, msg

        # Добавляем монеты
        self.storage.coins += item.price
        
        return True, f"Продано: {item.amount} {item.resource} за {item.price} монет"
