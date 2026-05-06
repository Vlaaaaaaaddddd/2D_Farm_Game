"""Меню торговца: магазин и крафт"""
from typing import Literal, Optional, Tuple
import pygame

from game.core import (
    COLORS,
    MENU_ITEM_X_OFFSET, MENU_ITEM_Y_OFFSET, TAB_LINE_Y_OFFSET,
    SHOP_BALANCE_Y_OFFSET, SHOP_ITEM_Y_START,
)
from game.ui.menus.base import BaseMenu
from game.config.recipes import CraftRecipe, ShopItem, SHOP_ITEMS
from game.entities import Player



class MerchantMenu(BaseMenu):
    """
    Меню торговца
    """

    def __init__(self, screen: pygame.Surface):
        super().__init__(screen, width=480, height=400, title="ТОРГОВЕЦ")
        self.shop_items = SHOP_ITEMS

    def prepare_open(self) -> None:
        """Сброс при открытии у торговца"""
        self.selected_index = 0

    def handle_input(
        self,
        event: pygame.event.Event,
        player: Player,
    ) -> Optional[Tuple[bool, str]]:
    

        if event.key == pygame.K_DOWN:
            n = len(self.shop_items)
            if n:
                self.move_selection(1, n)
            return None
        if event.key == pygame.K_UP:
            n = len(self.shop_items)
            if n:
                self.move_selection(-1, n)
            return None

        if event.key == pygame.K_SPACE:
            item: ShopItem = self.shop_items[self.selected_index]
            if item.is_buyable():
                return player.buy_item(item)
            return player.sell_resource(item)


        return None

    def draw(self, player: Player) -> None:
        self._draw_overlay()
        self._draw_window()

        tab = "МАГАЗИН"
        tab_surf = self.menu_font.render(tab, True, COLORS["SELECTION"])
        tab_x = self.x + (self.width - tab_surf.get_width()) // 2
        self.screen.blit(tab_surf, (tab_x, self.y + TAB_LINE_Y_OFFSET)) 

        balance = self.menu_font.render(
            f"Монеты: {player.storage.coins}  |  Дерево: {player.storage.wood}  Семена: {player.storage.seeds}",
            True,
            COLORS["BALANCE"],
        )
        self.screen.blit(balance, (self.x + MENU_ITEM_X_OFFSET, self.y + SHOP_BALANCE_Y_OFFSET))

        for i, item in enumerate(self.shop_items):
            self._draw_shop_item(item, i, player)

        self._draw_hint("SPACE - действие  |  TAB - выход")

    def _draw_shop_item(
        self,
        item: ShopItem,
        index: int,
        player: Player,
    ) -> None:
        is_selected = index == self.selected_index
        can_afford = self._can_afford_shop(item, player)
        color = COLORS["SELECTION"] if is_selected and can_afford else (
            COLORS["ERROR"] if is_selected else COLORS["INACTIVE"]
        )
        prefix = "> " if is_selected else "  "
        cost_str = f"{item.cost} мон." if item.is_buyable() else f"+{item.price} мон."
        text = f"{prefix}{item.name} ({cost_str})"
        surf = self.menu_font.render(text, True, color)
        y_pos = self.y + SHOP_ITEM_Y_START + index * MENU_ITEM_Y_OFFSET
        self.screen.blit(surf, (self.x + MENU_ITEM_X_OFFSET, y_pos))

    def _draw_craft_recipe(
        self,
        recipe: CraftRecipe,
        index: int,
        player: Player,
    ) -> None:
        is_selected = index == self.selected_index
        can_do = player.can_craft(recipe)
        color = COLORS["SELECTION"] if is_selected and can_do else (
            COLORS["ERROR"] if is_selected else COLORS["INACTIVE"]
        )
        prefix = "> " if is_selected else "  "
        line = (
            f"{prefix}{recipe.name}  (дерево {recipe.cost_wood}, семена {recipe.cost_seeds})"
        )
        surf = self.menu_font.render(line, True, color)
        y_pos = self.y + SHOP_ITEM_Y_START + index * MENU_ITEM_Y_OFFSET
        self.screen.blit(surf, (self.x + MENU_ITEM_X_OFFSET, y_pos))

    def _can_afford_shop(self, item: ShopItem, player: Player) -> bool:
        if item.is_buyable():
            return player.can_buy(item)
        if item.is_sellable():
            return player.can_sell(item)
        return False
