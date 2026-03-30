"""Экспорт меню."""
from game.ui.menus.base import BaseMenu
from game.ui.menus.craft import CraftMenu
from game.ui.menus.shop import ShopMenu

__all__ = [
    "BaseMenu",
    "CraftMenu",
    "ShopMenu",
]
