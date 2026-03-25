"""Отрисовка и UI компоненты."""
from __future__ import annotations
from typing import Optional, TYPE_CHECKING
import pygame

from game.core.enums import (
    CellType, GameState, COLORS, WIDTH, HEIGHT, CELL, ASSETS_DIR, TEXTURE_FILES
)
from game.config.recipes import CraftRecipe, ShopItem, CRAFT_RECIPES, SHOP_ITEMS
from game.core.events import EventManager

if TYPE_CHECKING:
    from game.world import World
    from game.entities import Player


class TextureManager:
    """Менеджер текстур."""

    def __init__(self):
        self.textures: dict[str, Optional[pygame.Surface]] = {}
        self._load()

    def _load(self) -> None:
        """Загрузить все текстуры."""
        for name, filename in TEXTURE_FILES.items():
            try:
                path = f"{ASSETS_DIR}/{filename}"
                image = pygame.image.load(path).convert_alpha()
                self.textures[name] = pygame.transform.scale(image, (CELL, CELL))
            except pygame.error as e:
                print(f"Не удалось загрузить {path}: {e}")
                self.textures[name] = None

    def get(self, name: str) -> Optional[pygame.Surface]:
        """Получить текстуру по имени."""
        return self.textures.get(name)


class Renderer:
    """Отрисовка игрового мира и объектов."""

    # Цвета типов событий
    EVENT_COLORS = {
        "success": (100, 255, 100),  # Зелёный
        "error": (255, 100, 100),    # Красный
        "info": (255, 255, 100),     # Жёлтый
    }

    # Константы отрисовки событий
    EVENT_PADDING = 5
    EVENT_LINE_HEIGHT = 25
    EVENT_MARGIN = 10

    # Константы отрисовки HUD
    HUD_PADDING = 5
    HUD_BG_COLOR = (0, 0, 0)

    # Маппинг типов клеток к текстурам объектов
    OBJECT_TEXTURES = {
        CellType.TREE: 'tree',
        CellType.STONE: 'stone',
        CellType.STAGE_1: 'stage1',
        CellType.STAGE_2: 'stage2',
        CellType.STAGE_3: 'stage3',
        CellType.PLANTED: 'tree',
    }

    # Типы клеток, которые используют текстуру грядки
    FARM_CELLS = frozenset({
        CellType.FARM_PLOT, CellType.STAGE_1, CellType.STAGE_2,
        CellType.STAGE_3, CellType.PLANTED
    })

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 24)
        self.title_font = pygame.font.SysFont(None, 40)
        self.menu_font = pygame.font.SysFont(None, 30)
        self.hint_font = pygame.font.SysFont(None, 20)
        self.textures = TextureManager()

    def draw_world(self, world: World) -> None:
        """Отрисовка мира."""
        self.screen.fill(COLORS['BG'])

        # Фон
        for x, y, cell in world.iter_cells():
            rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
            self._draw_background(cell, rect)

        # Объекты
        for x, y, cell in world.iter_cells():
            rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
            self._draw_object(cell, rect)

    def _draw_background(self, cell: CellType, rect: pygame.Rect) -> None:
        """Отрисовка фона клетки."""
        grass = self.textures.get('grass')
        farm = self.textures.get('farm_plot')

        if cell == CellType.EMPTY:
            if grass:
                self.screen.blit(grass, rect)
        elif cell in self.FARM_CELLS:
            if farm:
                self.screen.blit(farm, rect)
        elif grass:
            self.screen.blit(grass, rect)

    def _draw_object(self, cell: CellType, rect: pygame.Rect) -> None:
        """Отрисовка объекта клетки."""
        texture_name = self.OBJECT_TEXTURES.get(cell)
        if texture_name:
            texture = self.textures.get(texture_name)
            if texture:
                self.screen.blit(texture, rect)

    def draw_player(self, player: Player) -> None:
        """Отрисовка игрока."""
        rect = pygame.Rect(player.x * CELL, player.y * CELL, CELL, CELL)
        character = self.textures.get('character')
        if character:
            self.screen.blit(character, rect)

        # Индикатор мотыги
        if player.has_hoe:
            center = (player.x * CELL + CELL // 2, player.y * CELL + CELL // 2)
            pygame.draw.circle(self.screen, (0, 0, 0), center, 5)

    def draw_hud(self, player: Player) -> None:
        """Отрисовка HUD."""
        text = f"{player.inventory.get_inventory_str()} | TAB - меню"
        text_surf = self.font.render(text, True, COLORS['TEXT'])

        # Фон
        pygame.draw.rect(
            self.screen, self.HUD_BG_COLOR,
            (self.HUD_PADDING, self.HUD_PADDING,
             text_surf.get_width() + 2 * self.HUD_PADDING,
             text_surf.get_height() + 2 * self.HUD_PADDING)
        )
        self.screen.blit(text_surf, (2 * self.HUD_PADDING, 2 * self.HUD_PADDING))

    def draw_events(self, event_manager: EventManager) -> None:
        """Отрисовка активных событий."""
        events = event_manager.get_active()
        event_font = self.font

        # Рисуем события снизу вверх
        for i, event in enumerate(reversed(events)):
            color = self.EVENT_COLORS.get(event.event_type, (255, 255, 255))

            # Текст события
            text_surf = event_font.render(event.message, True, color)

            # Фон
            y_offset = i * self.EVENT_LINE_HEIGHT + self.EVENT_MARGIN
            rect_x = self.EVENT_PADDING
            rect_y = HEIGHT - text_surf.get_height() - 2 * self.EVENT_PADDING - y_offset

            pygame.draw.rect(
                self.screen, (0, 0, 0),
                (rect_x, rect_y, text_surf.get_width() + 2 * self.EVENT_PADDING,
                 text_surf.get_height() + 2 * self.EVENT_PADDING)
            )

            self.screen.blit(text_surf, (rect_x + self.EVENT_PADDING, rect_y + self.EVENT_PADDING))


class Menu:
    """Базовый класс меню."""

    # Константы позиционирования
    WINDOW_BORDER_WIDTH = 3
    TITLE_Y_OFFSET = 20
    HINT_Y_OFFSET = 30
    HINT_X_OFFSET = 80
    ITEM_X_OFFSET = 40
    ITEM_Y_OFFSET = 40
    ITEM_Y_START = 80

    def __init__(self, renderer: Renderer, width: int, height: int, title: str):
        self.renderer = renderer
        self.width = width
        self.height = height
        self.title = title
        self.selected_index = 0
        self.x = (WIDTH - width) // 2
        self.y = (HEIGHT - height) // 2

    def move_selection(self, delta: int, count: int) -> None:
        """Переместить выделение."""
        self.selected_index = (self.selected_index + delta) % count

    def _draw_overlay(self) -> None:
        """Затенение фона."""
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.renderer.screen.blit(overlay, (0, 0))

    def _draw_window(self) -> None:
        """Отрисовка окна меню."""
        screen = self.renderer.screen
        pygame.draw.rect(screen, COLORS['MENU_BG'],
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, COLORS['MENU_BORDER'],
                        (self.x, self.y, self.width, self.height), self.WINDOW_BORDER_WIDTH)

        # Заголовок
        title_surf = self.renderer.title_font.render(
            self.title, True, COLORS['TEXT']
        )
        title_x = self.x + (self.width - title_surf.get_width()) // 2
        screen.blit(title_surf, (title_x, self.y + self.TITLE_Y_OFFSET))


class CraftMenu(Menu):
    """Меню крафта."""

    def __init__(self, renderer: Renderer):
        super().__init__(renderer, width=400, height=300, title="КРАФТИНГ")
        self.recipes = CRAFT_RECIPES

    def handle_input(self, event: pygame.event.Event, player: Player) -> Optional[tuple[bool, str]]:
        """Обработка ввода. Возвращает результат действия или None."""
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.recipes))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.recipes))
        elif event.key == pygame.K_SPACE:
            recipe = self.get_selected_recipe()
            return player.inventory.craft(recipe)
        return None

    def get_selected_recipe(self) -> CraftRecipe:
        return self.recipes[self.selected_index]

    def draw(self, player: Player) -> None:
        """Отрисовка меню."""
        self._draw_overlay()
        self._draw_window()

        screen = self.renderer.screen
        for i, recipe in enumerate(self.recipes):
            self._draw_recipe(recipe, i, player, screen)

        hint = self.renderer.hint_font.render(
            "SPACE - создать | TAB - выход", True, (150, 150, 150)
        )
        screen.blit(hint, (self.x + self.HINT_X_OFFSET, self.y + self.height - self.HINT_Y_OFFSET))

    def _draw_recipe(self, recipe: CraftRecipe, index: int,
                     player: Player, screen: pygame.Surface) -> None:
        """Отрисовка рецепта."""
        is_selected = index == self.selected_index
        has_item = player.inventory.tools.get(recipe.key, False)
        can_craft = recipe.can_craft(player.inventory.wood, player.inventory.seeds, bool(has_item))

        if is_selected:
            color = COLORS['SELECTION'] if can_craft else COLORS['ERROR']
            prefix = "> "
        else:
            color = COLORS['INACTIVE']
            prefix = "  "

        cost_parts = []
        if recipe.cost_wood > 0:
            cost_parts.append(f"{recipe.cost_wood} дер.")
        if recipe.cost_seeds > 0:
            cost_parts.append(f"{recipe.cost_seeds} сем.")
        cost_str = ", ".join(cost_parts)

        text = f"{prefix}{recipe.name} ({cost_str})"
        text_surf = self.renderer.menu_font.render(text, True, color)
        screen.blit(text_surf, (self.x + self.ITEM_X_OFFSET, self.y + self.ITEM_Y_START + index * self.ITEM_Y_OFFSET))


class ShopMenu(Menu):
    """Меню магазина."""

    BALANCE_X_OFFSET = 140
    BALANCE_Y_OFFSET = 55
    SHOP_ITEM_Y_START = 100

    def __init__(self, renderer: Renderer):
        super().__init__(renderer, width=450, height=350, title="МАГАЗИН")
        self.items = SHOP_ITEMS

    def handle_input(self, event: pygame.event.Event, player: Player) -> Optional[tuple[bool, str]]:
        """Обработка ввода."""
        if event.key == pygame.K_DOWN:
            self.move_selection(1, len(self.items))
        elif event.key == pygame.K_UP:
            self.move_selection(-1, len(self.items))
        elif event.key == pygame.K_SPACE:
            item = self.get_selected_item()
            if item.is_buyable():
                return player.inventory.buy_item(item)
            else:
                return player.inventory.sell_resource(item)
        return None

    def get_selected_item(self) -> ShopItem:
        return self.items[self.selected_index]

    def draw(self, player: Player) -> None:
        """Отрисовка меню."""
        self._draw_overlay()
        self._draw_window()

        screen = self.renderer.screen

        # Баланс
        balance = self.renderer.menu_font.render(
            f"Монеты: {player.inventory.coins}", True, COLORS['BALANCE']
        )
        screen.blit(balance, (self.x + self.BALANCE_X_OFFSET, self.y + self.BALANCE_Y_OFFSET))

        for i, item in enumerate(self.items):
            self._draw_item(item, i, player, screen)

        hint = self.renderer.hint_font.render(
            "SPACE - купить/продать | TAB - выход", True, (150, 150, 150)
        )
        screen.blit(hint, (self.x + self.HINT_X_OFFSET, self.y + self.height - self.HINT_Y_OFFSET))

    def _draw_item(self, item: ShopItem, index: int,
                   player: Player, screen: pygame.Surface) -> None:
        """Отрисовка товара."""
        is_selected = index == self.selected_index
        can_afford = True

        if item.is_buyable():
            can_afford = player.inventory.coins >= item.cost
            if item.resource == "hoe" and player.inventory.has_hoe:
                can_afford = False
        elif item.is_sellable():
            if item.resource == "wood":
                can_afford = player.inventory.wood >= item.amount
            elif item.resource == "seeds":
                can_afford = player.inventory.seeds >= item.amount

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
        text_surf = self.renderer.menu_font.render(text, True, color)
        screen.blit(text_surf, (self.x + self.ITEM_X_OFFSET, self.y + self.SHOP_ITEM_Y_START + index * self.ITEM_Y_OFFSET))
