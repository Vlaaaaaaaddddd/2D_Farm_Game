"""Привязки клавиш."""
import pygame

# Действия в режиме GAME
GAME_KEYBINDS = {
    pygame.K_LEFT: "move_left",
    pygame.K_RIGHT: "move_right",
    pygame.K_UP: "move_up",
    pygame.K_DOWN: "move_down",
    pygame.K_f: "place_building",
    pygame.K_d: "destroy_building",
    pygame.K_s: "plant_seed",
    pygame.K_SPACE: "action_primary",
}

#Клавиша переключения режима
TOGGLE_STATE_KEY = pygame.K_TAB

BUILD_MENU_KEY = pygame.K_b
