"""Рендерер игрового мира."""
import pygame

from game.core.enums import CellType
from game.core.constants import COLORS
from game.config.config import CELL
from game.core.interfaces import IWorld
from game.ui.renderers.textures import TextureManager


class WorldRenderer:
    """
    Отрисовка игрового мира.
    
    Отвечает ТОЛЬКО за рендеринг мира (фон и объекты).
    """

    # Маппинг типов клеток к текстурам объектов
    OBJECT_TEXTURES = {
        CellType.TREE: 'tree',
        CellType.STONE: 'stone',
        CellType.STAGE_1: 'stage1',
        CellType.STAGE_2: 'stage2',
        CellType.STAGE_3: 'stage3',
        CellType.PLANTED: 'mature',
        CellType.SCARECROW: 'scarecrow',
    }

    # Типы клеток, которые используют текстуру грядки
    FARM_CELLS = frozenset({
        CellType.FARM_PLOT, CellType.STAGE_1, CellType.STAGE_2,
        CellType.STAGE_3, CellType.PLANTED
    })

    def __init__(self, screen: pygame.Surface, texture_manager: TextureManager):
        self.screen = screen
        self.textures = texture_manager

    def draw(self, world: IWorld) -> None:
        """
        Отрисовать мир.
        
        Args:
            world: Объект мира для отрисовки
        """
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
