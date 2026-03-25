"""Класс инвентаря игрока."""
from __future__ import annotations
from typing import Tuple
from game.config.recipes import CraftRecipe, ShopItem


class Inventory:
    """Инвентарь игрока: ресурсы, инструменты, операции с ними."""

    def __init__(self):
        self.wood = 5
        self.seeds = 0
        self.coins = 10
        self.tools: dict[str, int | bool] = {
            "hoe": False,
            "fence": 0,
            "super_seed": 0
        }

    @property
    def has_hoe(self) -> bool:
        return bool(self.tools.get("hoe"))

    def _add_resources(self, resource: str, amount: int) -> bool:
        """Добавить ресурс. Возвращает False если ресурс неизвестен."""
        if resource == "wood":
            self.wood += amount
        elif resource == "seeds":
            self.seeds += amount
        elif resource == "coins":
            self.coins += amount
        else:
            return False
        return True

    def _remove_resources(self, resource: str, amount: int) -> Tuple[bool, str]:
        """Убрать ресурс. Возвращает (успех, сообщение)."""
        if resource == "wood":
            if self.wood < amount:
                return False, "Недостаточно дерева"
            self.wood -= amount
        elif resource == "seeds":
            if self.seeds < amount:
                return False, "Недостаточно семян"
            self.seeds -= amount
        elif resource == "coins":
            if self.coins < amount:
                return False, "Недостаточно монет"
            self.coins -= amount
        else:
            return False, f"Неизвестный ресурс: {resource}"
        
        return True, ""

    def craft(self, recipe: CraftRecipe) -> Tuple[bool, str]:
        """Скрафтить предмет. Возвращает (успех, сообщение)."""
        has_item = self.tools.get(recipe.key, False)
        if not recipe.can_craft(self.wood, self.seeds, bool(has_item)):
            if recipe.key == "hoe" and has_item:
                return False, "У вас уже есть мотыга"
            return False, "Не хватает ресурсов"

        self.wood -= recipe.cost_wood
        self.seeds -= recipe.cost_seeds

        if recipe.key == "hoe":
            self.tools["hoe"] = True
        else:
            current = self.tools.get(recipe.key, 0)
            self.tools[recipe.key] = current + 1 if isinstance(current, int) else 1

        return True, f"Скрафчено: {recipe.name}"

    def buy_item(self, item: ShopItem) -> Tuple[bool, str]:
        """Купить предмет. Возвращает (успех, сообщение)."""
        if not item.is_buyable():
            return False, "Этот товар нельзя купить"

        if self.coins < item.cost:
            return False, "Недостаточно монет"

        if item.resource == "hoe" and self.has_hoe:
            return False, "У вас уже есть мотыга"

        self.coins -= item.cost

        if item.resource in ("wood", "seeds"):
            self._add_resources(item.resource, item.amount)
        elif item.resource == "hoe":
            self.tools["hoe"] = True

        return True, f"Куплено: {item.name}"

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """Продать ресурс. Возвращает (успех, сообщение)."""
        if not item.is_sellable():
            return False, "Этот товар нельзя продать"

        if item.resource not in ("wood", "seeds"):
            return False, "Неизвестный ресурс"

        # Проверка и списание ресурса
        success, msg = self._remove_resources(item.resource, item.amount)
        if not success:
            return False, msg

        self.coins += item.price
        return True, f"Продано: {item.amount} {item.resource} за {item.price} монет"

    def get_inventory_str(self) -> str:
        """Получить строку инвентаря для HUD."""
        hoe_status = "ЕСТЬ" if self.has_hoe else "НЕТ"
        return (f"Дерево: {self.wood} | Семена: {self.seeds} | "
                f"Монеты: {self.coins} | Мотыга: {hoe_status}")
