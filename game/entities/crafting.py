"""Система крафта."""
from __future__ import annotations
from typing import Tuple, TYPE_CHECKING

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
        if recipe.key == "hoe" and self.storage.has_hoe:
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
            if recipe.key == "hoe" and self.storage.has_hoe:
                return False, "У вас уже есть мотыга"
            return False, "Не хватает ресурсов"

        # Списываем ресурсы
        self.storage.wood -= recipe.cost_wood
        self.storage.seeds -= recipe.cost_seeds

        # Добавляем предмет
        if recipe.key == "hoe":
            self.storage.set_tool("hoe", True)
        else:
            current = self.storage.get_tool_count(recipe.key)
            if isinstance(current, int):
                self.storage.add_tool(recipe.key, 1)
            else:
                self.storage.set_tool(recipe.key, 1)

        return True, f"Скрафчено: {recipe.name}"
