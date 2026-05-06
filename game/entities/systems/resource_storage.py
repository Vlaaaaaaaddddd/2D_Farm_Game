"""Хранение и управление ресурсами игрока."""
from dataclasses import dataclass, field
from typing import Tuple

from game.core.enums import ResourceType
from game.core.errors import Errors


@dataclass
class ResourceStorage:
    """Хранение ресурсов игрока"""
    wood: int = 5
    seeds: int = 0
    coins: int = 10
    _tools: dict[str, int | bool] = field(default_factory=lambda: {
        "hoe": False,
        "hummer": False
    })

    @property
    def has_hoe(self) -> bool:
        return bool(self._tools.get("hoe"))
    
    @property
    def has_hummer(self) -> bool:
        return bool(self._tools.get("hummer"))

    def add_resource(self, resource: ResourceType, amount: int) -> bool:
        """
        Добавить ресурс.

        Args:
            resource: Тип ресурса (ResourceType)
            amount: Количество

        Returns:
            True если ресурс добавлен, False если тип ресурса неизвестен.
        """
        if resource == ResourceType.WOOD:
            self.wood += amount
        elif resource == ResourceType.SEEDS:
            self.seeds += amount
        elif resource == ResourceType.COINS:
            self.coins += amount
        else:
            return False
        return True

    def remove_resource(self, resource: ResourceType, amount: int) -> Tuple[bool, str]:
        """
        Убрать ресурс.

        Args:
            resource: Тип ресурса (ResourceType)
            amount: Количество

        Returns:
            (успех, сообщение об ошибке или пустая строка)
        """
        if resource == ResourceType.WOOD:
            if self.wood < amount:
                return False, Errors.NOT_ENOUGH_WOOD
            self.wood -= amount

        elif resource == ResourceType.SEEDS:
            if self.seeds < amount:
                return False, Errors.NOT_ENOUGH_SEEDS
            self.seeds -= amount

        elif resource == ResourceType.COINS:
            if self.coins < amount:
                return False, Errors.NOT_ENOUGH_COINS
            self.coins -= amount
        else:
            return False, f"{Errors.UNKNOWN_RESOURCE}: {resource.value}"

        return True, ""

    def has_resource(self, resource: ResourceType, amount: int) -> bool:
        if resource == ResourceType.WOOD:
            return self.wood >= amount
        elif resource == ResourceType.SEEDS:
            return self.seeds >= amount
        elif resource == ResourceType.COINS:
            return self.coins >= amount
        return False

    def get_tool_count(self, tool: str) -> int | bool:
        return self._tools.get(tool, False)

    def add_tool(self, tool: str, amount: int = 1) -> None:
        current = self._tools.get(tool, 0)
        if isinstance(current, int):
            self._tools[tool] = current + amount
        else:
            self._tools[tool] = amount

    def set_tool(self, tool: str, value: int | bool) -> None:
        self._tools[tool] = value

    def get_inventory_str(self) -> str:
        hoe_status = "ЕСТЬ" if self.has_hoe else "НЕТ"
        hummer_status = "ЕСТЬ" if self.has_hummer else "НЕТ"
        return (f"Дерево: {self.wood} | Семена: {self.seeds} | "
                f"Монеты: {self.coins} | Мотыга: {hoe_status} | "
                f"Молоток: {hummer_status}")
