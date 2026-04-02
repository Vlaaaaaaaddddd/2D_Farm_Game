"""Меню магазина."""
from __future__ import annotations
from typing import Optional, Tuple, TYPE_CHECKING
import pygame

from game.core import (
    COLORS,
    MENU_ITEM_X_OFFSET, MENU_ITEM_Y_OFFSET,
    SHOP_BALANCE_X_OFFSET, SHOP_BALANCE_Y_OFFSET, SHOP_ITEM_Y_START,
)
from game.ui.menus.base import BaseMenu
from game.config.recipes import ShopItem, SHOP_ITEMS

if TYPE_CHECKING:
    from game.entities import Player


class ShopMenu(BaseMenu):
    """
    Меню магазина.
    
    Отвечает за отображение товаров и навигацию.
    """

    BALANCE_X_OFFSET = 140
    BALANCE_Y_OFFSET = 55
    SHOP_ITEM_Y_START = 100

    def __init__(self, screen: pygame.Surface):
        super().__init__(screen, width=450, height=350, title="МАГАЗИН")
        self.items = SHOP_ITEMS

    def handle_input(
        self,
        event: pygame.event.Event,
        player: Player,
    ) -> Optional[Tuple[bool, str]]:
        """
        Обработка ввода.

        Args:
            event: Событие pygame
            player: Объект игрока (используется для проверок)

        Returns:
            (успех, сообщение) или None
        """
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.items))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.items))
        elif event.key == pygame.K_SPACE:
            item: ShopItem = self.get_selected_item()
            # Делегируем логику торговли TradingSystem
            if item.is_buyable():
                return player.trading.buy_item(item)
            else:
                return player.trading.sell_resource(item)
        return None

    def get_selected_item(self) -> ShopItem:
        """Получить выбранный товар."""
        return self.items[self.selected_index]

    def draw(self, player: Player) -> None:
        """
        Отрисовать меню.

        Args:
            player: Объект игрока для отображения баланса и доступности товаров
        """
        self._draw_overlay()
        self._draw_window()

        # Баланс
        balance: pygame.Surface = self.menu_font.render(
            f"Монеты: {player.storage.coins}", True, COLORS['BALANCE']
        )
        self.screen.blit(balance, (self.x + SHOP_BALANCE_X_OFFSET, self.y + SHOP_BALANCE_Y_OFFSET))

        for i, item in enumerate(self.items):
            self._draw_item(item, i, player)

        self._draw_hint("SPACE - купить/продать | TAB - выход")

    def _draw_item(
        self,
        item: ShopItem,
        index: int,
        player: Player,
    ) -> None:
        """Отрисовка товара."""
        is_selected: bool = index == self.selected_index
        color: Tuple[int, int, int] = self._get_item_color(item, player, is_selected)
        prefix: str = "> " if is_selected else "  "

        cost_str: str = f"{item.cost} мон." if item.is_buyable() else f"+{item.price} мон."

        text: str = f"{prefix}{item.name} ({cost_str})"
        text_surf: pygame.Surface = self.menu_font.render(text, True, color)
        y_pos: int = self.y + SHOP_ITEM_Y_START + index * MENU_ITEM_Y_OFFSET
        self.screen.blit(text_surf, (self.x + MENU_ITEM_X_OFFSET, y_pos))

    def _get_item_color(
        self,
        item: ShopItem,
        player: Player,
        is_selected: bool,
    ) -> Tuple[int, int, int]:
        """Определить цвет товара на основе доступности."""
        can_afford: bool = self._can_afford(item, player)
        
        if is_selected:
            return COLORS['SELECTION'] if can_afford else COLORS['ERROR']
        return COLORS['INACTIVE']

    def _can_afford(self, item: ShopItem, player: Player) -> bool:
        """Проверить доступность товара."""
        if item.is_buyable():
            return player.trading.can_buy(item)
        elif item.is_sellable():
            return player.trading.can_sell(item)
        return False
