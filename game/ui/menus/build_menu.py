from typing import Optional, Tuple
import pygame

from game.core import (
    COLORS,
    MENU_ITEM_X_OFFSET, MENU_ITEM_Y_OFFSET, SHOP_ITEM_Y_START,
)
from game.ui.menus.base import BaseMenu
from game.config.recipes import BUILD_RECIPES
from game.entities import Player
from game.core.enums import CellType

class BuildMenu(BaseMenu):
    def __init__(self, screen: pygame.Surface):
        super().__init__(screen, width=400, height=350, title="СТРОИТЕЛЬСТВО")
        self.recipes = list(BUILD_RECIPES.items()) # Список (CellType, CraftRecipe)

    def handle_input(self, event: pygame.event.Event, player: Player) -> Optional[Tuple[bool, str]]:
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.recipes))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.recipes))
        elif event.key == pygame.K_SPACE:
            cell_type, recipe = self.recipes[self.selected_index]
            
            # Проверка молотка
            if cell_type != CellType.FARM_PLOT and not player.has_hammer:
                return False, "Нужен молоток!"
                
            player.selected_building = cell_type
            return True, f"Выбран чертеж: {recipe.name}"
        return None

    def draw(self, player: Player) -> None:
        self._draw_overlay()
        self._draw_window()
        
        for i, (cell_type, recipe) in enumerate(self.recipes):
            self._draw_recipe_item(recipe, cell_type, i, player)
        
        self._draw_hint("SPACE - выбрать чертеж | B - закрыть")
        
    def _draw_recipe_item(
        self,
        recipe,
        cell_type: CellType,
        index: int,
        player: Player,
    ) -> None:
        is_selected = index == self.selected_index
        can_afford = player.storage.wood >= recipe.cost_wood and player.storage.seeds >= recipe.cost_seeds
        
        # Для фермы не нужен молоток
        can_build = can_afford and (cell_type == CellType.FARM_PLOT or player.has_hummer)
        
        color = COLORS["SELECTION"] if is_selected and can_build else (
            COLORS["ERROR"] if is_selected else COLORS["INACTIVE"]
        )
        prefix = "> " if is_selected else "  "
        
        # Добавляем пометку о молотке если нужно
        hammer_required = " (молоток)" if cell_type != CellType.FARM_PLOT else ""
        line = f"{prefix}{recipe.name}  (дерево {recipe.cost_wood}, семена {recipe.cost_seeds}){hammer_required}"
        surf = self.menu_font.render(line, True, color)
        y_pos = self.y + SHOP_ITEM_Y_START + index * MENU_ITEM_Y_OFFSET
        self.screen.blit(surf, (self.x + MENU_ITEM_X_OFFSET, y_pos))