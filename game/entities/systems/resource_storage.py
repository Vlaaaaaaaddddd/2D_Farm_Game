"""Хранение и управление ресурсами игрока."""
from dataclasses import dataclass, field
from typing import Tuple

from game.config.enums import ResourceType
from game.config.settings import (
    STARTING_WOOD,
    STARTING_SEEDS,
    STARTING_COINS,
    STARTING_TOOLS,
)
from game.config.errors import Errors


@dataclass
class ResourceStorage:
    """Хранение ресурсов игрока"""
    wood: int = STARTING_WOOD
    seeds: int = STARTING_SEEDS
    coins: int = STARTING_COINS
    _tools: dict[str, bool] = field(default_factory=lambda: STARTING_TOOLS.copy())

    def to_dict(self) -> dict:
        return {
            "wood": self.wood,
            "seeds": self.seeds,
            "coins": self.coins,
            "tools": self._tools.copy()
        }

    def from_dict(self, data: dict) -> None:
        self.wood = data.get("wood", self.wood)
        self.seeds = data.get("seeds", self.seeds)
        self.coins = data.get("coins", self.coins)
        if "tools" in data:
            self._tools.update(data["tools"])

    @property
    def has_hoe(self) -> bool:
        return self._tools.get("hoe", False)

    @property
    def has_hummer(self) -> bool:
        return self._tools.get("hummer", False)

    def add_resource(self, resource: ResourceType, amount: int) -> bool:
        """Добавить ресурс"""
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
        """Убрать ресурс"""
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

    def set_tool(self, tool: str, owned: bool) -> None:
        self._tools[tool] = owned

    def get_inventory_str(self) -> str:
        hoe_status = "ЕСТЬ" if self.has_hoe else "НЕТ"
        hummer_status = "ЕСТЬ" if self.has_hummer else "НЕТ"
        return (f"Дерево: {self.wood} | Семена: {self.seeds} | "
                f"Монеты: {self.coins} | Мотыга: {hoe_status} | "
                f"Молоток: {hummer_status}")
