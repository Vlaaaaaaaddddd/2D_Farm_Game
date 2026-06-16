import pygame
from game.config import (
    COLORS,
    CELL,
    SCREEN_WIDTH_CELLS,
    SCREEN_HEIGHT_CELLS,
    MENU_ITEM_X_OFFSET,
    MENU_ITEM_Y_OFFSET,
    MENU_ITEM_Y_START,
    MINI_MENUS_HIGHT, 
    MINI_MENUS_WIDTH,
    MainMenuAction,
    PauseMenuAction
)
from game.ui.menus.base import BaseMenu

class PauseMenu(BaseMenu):
    """Класс меню паузы"""
    def __init__(self, screen: pygame.Surface):
        self.options = ["ПРОДОЛЖИТЬ", "СОХРАНИТЬ ИГРУ", "В ГЛАВНОЕ МЕНЮ"]
        super().__init__(screen, width=MINI_MENUS_WIDTH, height=MINI_MENUS_HIGHT, title="ПАУЗА")

    def handle_input(self, event: pygame.event.Event) -> PauseMenuAction:
        if event.type != pygame.KEYDOWN:
            return PauseMenuAction.NONE
        if event.key == pygame.K_ESCAPE:
            return PauseMenuAction.RESUME

        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.options))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.options))
            
        elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
            selected_option = self.options[self.selected_index]
            if selected_option == "ПРОДОЛЖИТЬ":
                return PauseMenuAction.RESUME
            elif selected_option == "СОХРАНИТЬ ИГРУ":
                return PauseMenuAction.SAVE_GAME
            elif selected_option == "В ГЛАВНОЕ МЕНЮ":
                return PauseMenuAction.QUIT_TO_MAIN_MENU
        return PauseMenuAction.NONE

    def draw(self) -> None:
        self._draw_overlay() 
        self._draw_window() 
        
        for i, option in enumerate(self.options):
            is_selected = (i == self.selected_index)
            color = COLORS["SELECTION"] if is_selected else COLORS["TEXT"]
            
            prefix = "> " if is_selected else "  "
            text_surface = self.menu_font.render(f"{prefix}{option}", True, color)
            
            item_x = self.x + MENU_ITEM_X_OFFSET
            item_y = self.y + MENU_ITEM_Y_START + i * MENU_ITEM_Y_OFFSET
            self.screen.blit(text_surface, (item_x, item_y))