"""Хранение и управление ресурсами игрока."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Tuple


@dataclass
class ResourceStorage:
    """
    Хранит ресурсы игрока.
    
    Отвечает за хранение и простые операции с ресурсами.
    """
    wood: int = 5
    seeds: int = 0
    coins: int = 10
    tools: dict[str, int | bool] = field(default_factory=lambda: {
        "hoe": False,
        "fence": 0,
        "super_seed": 0
    })

    @property
    def has_hoe(self) -> bool:
        """Проверить наличие мотыги."""
        return bool(self.tools.get("hoe"))

    def add_resource(self, resource: str, amount: int) -> bool:
        """
        Добавить ресурс.
        
        Returns:
            True если ресурс добавлен, False если тип ресурса неизвестен.
        """
        if resource == "wood":
            self.wood += amount
        elif resource == "seeds":
            self.seeds += amount
        elif resource == "coins":
            self.coins += amount
        else:
            return False
        return True

    def remove_resource(self, resource: str, amount: int) -> Tuple[bool, str]:
        """
        Убрать ресурс.
        
        Returns:
            (успех, сообщение об ошибке или пустая строка)
        """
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

    def has_resource(self, resource: str, amount: int) -> bool:
        """Проверить наличие ресурса в нужном количестве."""
        if resource == "wood":
            return self.wood >= amount
        elif resource == "seeds":
            return self.seeds >= amount
        elif resource == "coins":
            return self.coins >= amount
        return False

    def get_tool_count(self, tool: str) -> int | bool:
        """Получить количество инструмента или False если нет."""
        return self.tools.get(tool, False)

    def add_tool(self, tool: str, amount: int = 1) -> None:
        """Добавить инструмент (увеличить счётчик)."""
        current = self.tools.get(tool, 0)
        if isinstance(current, int):
            self.tools[tool] = current + amount
        else:
            self.tools[tool] = amount

    def set_tool(self, tool: str, value: int | bool) -> None:
        """Установить значение инструмента."""
        self.tools[tool] = value

    def get_inventory_str(self) -> str:
        """Получить строку инвентаря для HUD."""
        hoe_status = "ЕСТЬ" if self.has_hoe else "НЕТ"
        return (f"Дерево: {self.wood} | Семена: {self.seeds} | "
                f"Монеты: {self.coins} | Мотыга: {hoe_status}")
