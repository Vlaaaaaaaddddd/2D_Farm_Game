"""Система крафта."""
from __future__ import annotations
from typing import Tuple, TYPE_CHECKING

from game.core.enums import ResourceType
from game.core.errors import Errors, Messages

if TYPE_CHECKING:
    from game.entities.resources import ResourceStorage
    from game.config.recipes import CraftRecipe


class CraftingSystem:
    """
    Система крафта предметов.
    
    Отвечает за логику создания предметов по рецептам.
    """

    def __init__(self, storage: ResourceStorage):
        self.storage = storage

    def can_craft(self, recipe: CraftRecipe) -> bool:
        """
        Проверить возможность крафта рецепта.

        Args:
            recipe: Рецепт для проверки

        Returns:
            True если можно скрафтить
        """
        # Проверка на уникальный предмет (мотыга)
        if recipe.key == ResourceType.HOE and self.storage.has_hoe:
            return False

        return recipe.can_craft(
            wood=self.storage.wood,
            seeds=self.storage.seeds,
            has_item=self.storage.has_hoe
        )

    def craft(self, recipe: CraftRecipe) -> Tuple[bool, str]:
        """
        Скрафтить предмет по рецепту.

        Args:
            recipe: Рецепт для крафта

        Returns:
            (успех, сообщение)
        """
        # Проверка возможности крафта
        if not self.can_craft(recipe):
            if recipe.key == ResourceType.HOE and self.storage.has_hoe:
                return False, Errors.ALREADY_HAS_HOE
            return False, Errors.NOT_ENOUGH_RESOURCES

        # Списываем ресурсы
        self.storage.wood -= recipe.cost_wood
        self.storage.seeds -= recipe.cost_seeds

        # Добавляем предмет
        if recipe.key == ResourceType.HOE:
            self.storage.set_tool(ResourceType.HOE.value, True)
        else:
            current = self.storage.get_tool_count(recipe.key.value)
            if isinstance(current, int):
                self.storage.add_tool(recipe.key.value, 1)
            else:
                self.storage.set_tool(recipe.key.value, 1)

        return True, Messages.ITEM_CRAFTED.format(recipe.name)
