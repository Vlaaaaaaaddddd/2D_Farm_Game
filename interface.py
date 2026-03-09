# interface.py
import pygame
from config import *


class Renderer:
    """Отрисовка игрового мира, игрока и интерфейса."""
    
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 24)
        self.title_font = pygame.font.SysFont(None, 40)
        self.menu_font = pygame.font.SysFont(None, 30)
        self.hint_font = pygame.font.SysFont(None, 20)
        self.textures = self._load_textures()

    def _load_textures(self):
        """Загружает все текстуры из папки assets."""
        textures = {}
        texture_files = {
            'grass': 'grass.png',
            'farm_plot': 'farm_plot.png',
            'tree': 'tree.png',
            'stone': 'stone.png',
            'stage1': 'stage1.png',
            'stage2': 'stage2.png',
            'stage3': 'stage3.png',
            'character': 'character_front.png',
        }
        
        for name, filename in texture_files.items():
            try:
                path = f"{ASSETS_DIR}/{filename}"
                image = pygame.image.load(path).convert_alpha()
                textures[name] = pygame.transform.scale(image, (CELL, CELL))
            except pygame.error as e:
                print(f"Не удалось загрузить {path}: {e}")
                textures[name] = None
        return textures

    def draw_world(self, world):
        """Отрисовка игрового мира (фон + объекты)."""
        self.screen.fill(COLORS['BG'])
        
        # Первый проход: фон (трава или грядка)
        for y, row in enumerate(world.grid):
            for x, cell in enumerate(row):
                rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
                self._draw_background(cell, rect)
        
        # Второй проход: объекты поверх фона
        for y, row in enumerate(world.grid):
            for x, cell in enumerate(row):
                rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
                self._draw_object(cell, rect)

    def _draw_background(self, cell, rect):
        """Рисует фон клетки (трава или грядка)."""
        if cell == EMPTY:
            if self.textures.get('grass'):
                self.screen.blit(self.textures['grass'], rect)
        elif cell == FARM_PLOT:
            if self.textures.get('farm_plot'):
                self.screen.blit(self.textures['farm_plot'], rect)
        elif cell in (STAGE_1, STAGE_2, STAGE_3, PLANTED):
            if self.textures.get('farm_plot'):
                self.screen.blit(self.textures['farm_plot'], rect)
        elif self.textures.get('grass'):
            self.screen.blit(self.textures['grass'], rect)

    def _draw_object(self, cell, rect):
        """Рисует объект на клетке (дерево, камень, растение)."""
        if cell == TREE and self.textures.get('tree'):
            self.screen.blit(self.textures['tree'], rect)
        elif cell == STONE and self.textures.get('stone'):
            self.screen.blit(self.textures['stone'], rect)
        elif cell == STAGE_1 and self.textures.get('stage1'):
            self.screen.blit(self.textures['stage1'], rect)
        elif cell == STAGE_2 and self.textures.get('stage2'):
            self.screen.blit(self.textures['stage2'], rect)
        elif cell == STAGE_3 and self.textures.get('stage3'):
            self.screen.blit(self.textures['stage3'], rect)
        elif cell == PLANTED and self.textures.get('tree'):
            self.screen.blit(self.textures['tree'], rect)

    def draw_player(self, player):
        """Отрисовка игрока."""
        rect = pygame.Rect(player.x * CELL, player.y * CELL, CELL, CELL)
        if self.textures.get('character'):
            self.screen.blit(self.textures['character'], rect)
        
        # Метка мотыги
        if player.tools.get("hoe"):
            center = (player.x * CELL + CELL // 2, player.y * CELL + CELL // 2)
            pygame.draw.circle(self.screen, (0, 0, 0), center, 5)

    def draw_hud(self, player):
        """Отрисовка HUD (инвентарь)."""
        hoe_status = "ЕСТЬ" if player.tools.get("hoe") else "НЕТ"
        text = f"Дерево: {player.wood} | Семена: {player.seeds} | Мотыга: {hoe_status} | Крафт: [TAB]"
        
        text_surf = self.font.render(text, True, COLORS['TEXT'])
        padding = 5
        pygame.draw.rect(self.screen, (0, 0, 0), 
                        (padding, padding, text_surf.get_width() + 2 * padding, text_surf.get_height() + 2 * padding))
        self.screen.blit(text_surf, (2 * padding, 2 * padding))


class CraftMenu:
    """Меню крафта."""
    
    def __init__(self, renderer):
        self.renderer = renderer
        self.selected_index = 0
        self.recipes = CRAFT_RECIPES
        self.width, self.height = 400, 300
        self.x = (WIDTH - self.width) // 2
        self.y = (HEIGHT - self.height) // 2

    def move_selection(self, delta):
        self.selected_index = (self.selected_index + delta) % len(self.recipes)

    def get_selected_recipe(self):
        return self.recipes[self.selected_index]

    def draw(self, player):
        screen = self.renderer.screen
        
        # Затенение фона
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Окно меню
        pygame.draw.rect(screen, COLORS['MENU_BG'], (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, COLORS['MENU_BORDER'], (self.x, self.y, self.width, self.height), 3)
        
        # Заголовок
        title = self.renderer.title_font.render("КРАФТИНГ", True, COLORS['TEXT'])
        screen.blit(title, (self.x + 120, self.y + 20))
        
        # Список рецептов
        for i, recipe in enumerate(self.recipes):
            self._draw_recipe_item(recipe, i, player, screen)
        
        # Подсказка
        hint = self.renderer.hint_font.render("SPACE - создать | TAB - выход", True, (150, 150, 150))
        screen.blit(hint, (self.x + 80, self.y + self.height - 30))

    def _draw_recipe_item(self, recipe, index, player, screen):
        """Рисует один пункт рецепта."""
        is_selected = (index == self.selected_index)
        can_afford = player.can_afford(recipe)
        
        # Цвет и префикс
        if is_selected:
            color = COLORS['SELECTION'] if can_afford else COLORS['ERROR']
            prefix = "> "
        else:
            color = COLORS['INACTIVE']
            prefix = "  "
        
        # Текст цены
        cost_parts = []
        if recipe["cost_wood"] > 0:
            cost_parts.append(f"{recipe['cost_wood']} дер.")
        if recipe["cost_seeds"] > 0:
            cost_parts.append(f"{recipe['cost_seeds']} сем.")
        cost_str = ", ".join(cost_parts)
        
        text_str = f"{prefix}{recipe['name']} ({cost_str})"
        text_surf = self.renderer.menu_font.render(text_str, True, color)
        screen.blit(text_surf, (self.x + 40, self.y + 80 + index * 40))