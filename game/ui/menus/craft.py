"""Меню крафта."""
from __future__ import annotations
from typing import Optional, Tuple, TYPE_CHECKING
import pygame

from game.core import (
    COLORS,
    MENU_ITEM_X_OFFSET, MENU_ITEM_Y_OFFSET, MENU_ITEM_Y_START,
)
from game.ui.menus.base import BaseMenu
from game.config.recipes import CraftRecipe, CRAFT_RECIPES

if TYPE_CHECKING:
    from game.entities import Player


class CraftMenu(BaseMenu):
    """
    Меню крафта.
    
    Отвечает за отображение рецептов и навигацию.
    """

    def __init__(self, screen: pygame.Surface):
        super().__init__(screen, width=400, height=300, title="КРАФТИНГ")
        self.recipes = CRAFT_RECIPES

    def handle_input(
        self,
        event: pygame.event.Event,
        player: Player,
    ) -> Optional[Tuple[bool, str]]:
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
            recipe: CraftRecipe = self.get_selected_recipe()
            # Делегируем логику крафта CraftingSystem
            return player.crafting.craft(recipe)
        return None

    def get_selected_recipe(self) -> CraftRecipe:
        """Получить выбранный рецепт."""
        return self.recipes[self.selected_index]

    def draw(self, player: Player) -> None:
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

    def _draw_recipe(
        self,
        recipe: CraftRecipe,
        index: int,
        player: Player,
    ) -> None:
        """Отрисовка рецепта."""
        is_selected: bool = index == self.selected_index
        color: Tuple[int, int, int] = self._get_recipe_color(recipe, player, is_selected)
        prefix: str = "> " if is_selected else "  "

        cost_parts: list[str] = []
        if recipe.cost_wood > 0:
            cost_parts.append(f"{recipe.cost_wood} дер.")
        if recipe.cost_seeds > 0:
            cost_parts.append(f"{recipe.cost_seeds} сем.")
        cost_str: str = ", ".join(cost_parts)

        text: str = f"{prefix}{recipe.name} ({cost_str})"
        text_surf: pygame.Surface = self.menu_font.render(text, True, color)
        y_pos: int = self.y + MENU_ITEM_Y_START + index * MENU_ITEM_Y_OFFSET
        self.screen.blit(text_surf, (self.x + MENU_ITEM_X_OFFSET, y_pos))

    def _get_recipe_color(
        self,
        recipe: CraftRecipe,
        player: Player,
        is_selected: bool,
    ) -> Tuple[int, int, int]:
        """Определить цвет рецепта на основе доступности."""
        can_craft: bool = player.crafting.can_craft(recipe)
        
        if is_selected:
            return COLORS['SELECTION'] if can_craft else COLORS['ERROR']
        return COLORS['INACTIVE']
