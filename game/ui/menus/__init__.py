"""Экспорт меню."""
from game.ui.menus.base import BaseMenu
from game.ui.menus.merchant_menu import MerchantMenu
from game.ui.menus.build_menu import BuildMenu
from game.ui.menus.main_menu import MainMenu
from game.ui.menus.pause_menu import PauseMenu

__all__ = [
    "BaseMenu",
    "MerchantMenu",
    "BuildMenu", 
    "MainMenu",
    "PauseMenu"
]
