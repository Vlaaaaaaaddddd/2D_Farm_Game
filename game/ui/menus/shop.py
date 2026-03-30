"""Меню магазина."""
from __future__ import annotations
from typing import Optional, Tuple
import pygame

from game.ui.menus.base import BaseMenu
from game.config.recipes import ShopItem, SHOP_ITEMS
from game.core.enums import COLORS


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

    def handle_input(self, event: pygame.event.Event, player) -> Optional[Tuple[bool, str]]:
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
            item = self.get_selected_item()
            # Делегируем логику торговли TradingSystem
            if item.is_buyable():
                return player.trading.buy_item(item)
            else:
                return player.trading.sell_resource(item)
        return None

    def get_selected_item(self) -> ShopItem:
        """Получить выбранный товар."""
        return self.items[self.selected_index]

    def draw(self, player) -> None:
        """
        Отрисовать меню.
        
        Args:
            player: Объект игрока для отображения баланса и доступности товаров
        """
        self._draw_overlay()
        self._draw_window()

        # Баланс
        balance = self.menu_font.render(
            f"Монеты: {player.storage.coins}", True, COLORS['BALANCE']
        )
        self.screen.blit(balance, (self.x + self.BALANCE_X_OFFSET, self.y + self.BALANCE_Y_OFFSET))

        for i, item in enumerate(self.items):
            self._draw_item(item, i, player)

        self._draw_hint("SPACE - купить/продать | TAB - выход")

    def _draw_item(self, item: ShopItem, index: int, player) -> None:
        """Отрисовка товара."""
        is_selected = index == self.selected_index
        can_afford = self._can_afford(item, player)

        if is_selected:
            color = COLORS['SELECTION'] if can_afford else COLORS['ERROR']
            prefix = "> "
        else:
            color = COLORS['INACTIVE']
            prefix = "  "

        if item.is_buyable():
            cost_str = f"{item.cost} мон."
        else:
            cost_str = f"+{item.price} мон."

        text = f"{prefix}{item.name} ({cost_str})"
        text_surf = self.menu_font.render(text, True, color)
        y_pos = self.y + self.SHOP_ITEM_Y_START + index * self.ITEM_Y_OFFSET
        self.screen.blit(text_surf, (self.x + self.ITEM_X_OFFSET, y_pos))

    def _can_afford(self, item: ShopItem, player) -> bool:
        """Проверить доступность товара."""
        if item.is_buyable():
            return player.trading.can_buy(item)
        elif item.is_sellable():
            return player.trading.can_sell(item)
        return False
