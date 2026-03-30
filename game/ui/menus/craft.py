"""Меню крафта."""
from __future__ import annotations
from typing import Optional, Tuple
import pygame

from game.ui.menus.base import BaseMenu
from game.config.recipes import CraftRecipe, CRAFT_RECIPES
from game.core.enums import COLORS


class CraftMenu(BaseMenu):
    """
    Меню крафта.
    
    Отвечает за отображение рецептов и навигацию.
    """

    def __init__(self, screen: pygame.Surface):
        super().__init__(screen, width=400, height=300, title="КРАФТИНГ")
        self.recipes = CRAFT_RECIPES

    def handle_input(self, event: pygame.event.Event, player) -> Optional[Tuple[bool, str]]:
        """
        Обработка ввода.
        
        Args:
            event: Событие pygame
            player: Объект игрока (используется для проверки возможностей крафта)
            
        Returns:
            (успех, сообщение) или None
        """
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.recipes))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.recipes))
        elif event.key == pygame.K_SPACE:
            recipe = self.get_selected_recipe()
            # Делегируем логику крафта CraftingSystem
            return player.crafting.craft(recipe)
        return None

    def get_selected_recipe(self) -> CraftRecipe:
        """Получить выбранный рецепт."""
        return self.recipes[self.selected_index]

    def draw(self, player) -> None:
        """
        Отрисовать меню.
        
        Args:
            player: Объект игрока для отображения доступности рецептов
        """
        self._draw_overlay()
        self._draw_window()

        for i, recipe in enumerate(self.recipes):
            self._draw_recipe(recipe, i, player)

        self._draw_hint("SPACE - создать | TAB - выход")

    def _draw_recipe(self, recipe: CraftRecipe, index: int, player) -> None:
        """Отрисовка рецепта."""
        is_selected = index == self.selected_index
        can_craft = player.crafting.can_craft(recipe)

        if is_selected:
            color = COLORS['SELECTION'] if can_craft else COLORS['ERROR']
            prefix = "> "
        else:
            color = COLORS['INACTIVE']
            prefix = "  "

        cost_parts = []
        if recipe.cost_wood > 0:
            cost_parts.append(f"{recipe.cost_wood} дер.")
        if recipe.cost_seeds > 0:
            cost_parts.append(f"{recipe.cost_seeds} сем.")
        cost_str = ", ".join(cost_parts)

        text = f"{prefix}{recipe.name} ({cost_str})"
        text_surf = self.menu_font.render(text, True, color)
        y_pos = self.y + self.ITEM_Y_START + index * self.ITEM_Y_OFFSET
        self.screen.blit(text_surf, (self.x + self.ITEM_X_OFFSET, y_pos))
