# interface.py
import pygame
from config import *

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 24)
        self.title_font = pygame.font.SysFont(None, 40)
        self.menu_font = pygame.font.SysFont(None, 30)
        self.hint_font = pygame.font.SysFont(None, 20)

    def draw_world(self, world):
        self.screen.fill(COLORS['BG'])
        for y, row in enumerate(world.grid):
            for x, cell in enumerate(row):
                rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
                pygame.draw.rect(self.screen, COLORS[cell], rect)
                pygame.draw.rect(self.screen, COLORS['GRID_BORDER'], rect, 1)

    def draw_player(self, player):
        rect = pygame.Rect(player.x * CELL, player.y * CELL, CELL, CELL)
        pygame.draw.rect(self.screen, COLORS['PLAYER'], rect)
        
        # Если есть мотыга, рисуем метку
        if player.tools["hoe"]:
            center = (player.x * CELL + CELL // 2, player.y * CELL + CELL // 2)
            pygame.draw.circle(self.screen, (0, 0, 0), center, 5)

    def draw_hud(self, player):
        hoe_status = "ЕСТЬ" if player.tools["hoe"] else "НЕТ"
        text = f"Дерево: {player.wood} | Семена: {player.seeds} | Мотыга: {hoe_status} | Крафт: [TAB]"
        
        text_surf = self.font.render(text, True, COLORS['TEXT'])
        # Подложка
        pygame.draw.rect(self.screen, (0, 0, 0), (5, 5, text_surf.get_width() + 10, 30))
        self.screen.blit(text_surf, (10, 10))

class CraftMenu:
    def __init__(self, renderer):
        self.renderer = renderer
        self.selected_index = 0
        self.recipes = CRAFT_RECIPES
        
        # Размеры меню
        self.width, self.height = 400, 300
        self.x = (WIDTH - self.width) // 2
        self.y = (HEIGHT - self.height) // 2

    def move_selection(self, delta):
        self.selected_index = (self.selected_index + delta) % len(self.recipes)

    def get_selected_recipe(self):
        return self.recipes[self.selected_index]

    def draw(self, player):
        screen = self.renderer.screen
        
        # 1. Затененный фон
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        # 2. Окно
        pygame.draw.rect(screen, COLORS['MENU_BG'], (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, COLORS['MENU_BORDER'], (self.x, self.y, self.width, self.height), 3)

        # 3. Заголовок
        title = self.renderer.title_font.render("КРАФТИНГ", True, COLORS['TEXT'])
        screen.blit(title, (self.x + 120, self.y + 20))

        # 4. Список
        for i, recipe in enumerate(self.recipes):
            color = COLORS['INACTIVE']
            prefix = "  "
            
            if i == self.selected_index:
                color = COLORS['SELECTION']
                prefix = "> "
            
            can_afford = player.can_afford(recipe)
            
            # Формирование текста цены
            cost_parts = []
            if recipe["cost_wood"] > 0: cost_parts.append(f"{recipe['cost_wood']} дер.")
            if recipe["cost_seeds"] > 0: cost_parts.append(f"{recipe['cost_seeds']} сем.")
            cost_str = ", ".join(cost_parts)
            
            text_str = f"{prefix}{recipe['name']} ({cost_str})"
            
            # Красный цвет, если не хватает ресурсов и пункт выбран
            if not can_afford and i == self.selected_index:
                color = COLORS['ERROR']
            
            text_surf = self.renderer.menu_font.render(text_str, True, color)
            screen.blit(text_surf, (self.x + 40, self.y + 80 + i * 40))

        # 5. Подсказка
        hint = self.renderer.hint_font.render("SPACE - создать | TAB - выход", True, (150, 150, 150))
        screen.blit(hint, (self.x + 80, self.y + self.height - 30))