"""Экспорт меню."""
from game.ui.menus.base import BaseMenu
from game.ui.menus.merchant_menu import MerchantMenu
from game.ui.menus.build_menu import BuildMenu

__all__ = [
    "BaseMenu",
    "MerchantMenu",
    "BuildMenu"
]
