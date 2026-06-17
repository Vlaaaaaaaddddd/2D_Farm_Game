import pygame
from game.config import (
    COLORS,
    CELL,
    SCREEN_WIDTH_CELLS,
    SCREEN_HEIGHT_CELLS,
    MENU_ITEM_X_OFFSET,
    MENU_ITEM_Y_OFFSET,
    MENU_ITEM_Y_START,
    GameState, 
    MainMenuAction
)
from game.ui.menus.base import BaseMenu
from game.save_system import SaveSystem
from typing import Optional

class MainMenu(BaseMenu):
    """Класс главного меню"""
    def __init__(self, screen: pygame.Surface, sound_manager):
        self.options = ["НОВАЯ ИГРА", "ЗАГРУЗИТЬ ИГРУ","МУЗЫКА: ВКЛ", "ВЫХОД"]
        total_width = SCREEN_WIDTH_CELLS * CELL
        total_height = SCREEN_HEIGHT_CELLS * CELL
        super().__init__(
            screen,
            width=total_width,
            height=total_height,
            title="FARM",
            sound_manager=sound_manager,
        )

    def set_music_text(self, enabled: bool) -> None:
        self.options[2] = f"МУЗЫКА: {'ВКЛ' if enabled else 'ВЫКЛ'}"

    def handle_input(self, event: pygame.event.Event):
        if event.type != pygame.KEYDOWN:
            return MainMenuAction.NONE
        
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.options))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.options))


        elif event.key == pygame.K_SPACE:
            selected_option = self.options[self.selected_index]
            if selected_option == "НОВАЯ ИГРА":
                self.sound_manager.play("choose")
                return MainMenuAction.START_NEW_GAME
            elif selected_option == "ЗАГРУЗИТЬ ИГРУ" and SaveSystem.save_exists():
                self.sound_manager.play("choose")
                return MainMenuAction.LOAD_EXISTING_GAME
            elif selected_option == "ЗАГРУЗИТЬ ИГРУ":
                self.sound_manager.play("error")
            elif selected_option.startswith("МУЗЫКА"):
                self.sound_manager.play("choose")
                return MainMenuAction.TOGGLE_MUSIC
            elif selected_option == "ВЫХОД":
                self.sound_manager.play("choose")
                return MainMenuAction.QUIT_APPLICATION
        return MainMenuAction.NONE

    def draw(self) -> None:
        self._draw_window()
        has_save = SaveSystem.save_exists()
        for i, option in enumerate(self.options):
            is_selected = (i == self.selected_index)
            if option == "ЗАГРУЗИТЬ ИГРУ" and not has_save:
                color = COLORS["INACTIVE"]
            elif is_selected:
                color = COLORS["SELECTION"]
            else:
                color = COLORS["TEXT"]

            prefix = "> " if is_selected else "  "
            text_surface = self.menu_font.render(f"{prefix}{option}", True, color)
            item_x = self.x + MENU_ITEM_X_OFFSET
            item_y = self.y + MENU_ITEM_Y_START + i * MENU_ITEM_Y_OFFSET
            self.screen.blit(text_surface, (item_x, item_y))

        self._draw_hint("↑↓ - Навигация | SPACE - Выбрать")

