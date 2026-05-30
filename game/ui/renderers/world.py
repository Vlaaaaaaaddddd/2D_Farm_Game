import pygame

from game.core.enums import CellType
from game.core.constants import COLORS
from game.config import CELL
from game.core.interfaces import IWorld
from game.ui.renderers.textures import TextureManager
from game.ui.camera import Camera


class WorldRenderer:
    """
    Отрисовка игрового мира
    """

    OBJECT_TEXTURES = {
        CellType.TREE: 'tree',
        CellType.STONE: 'stone',
        CellType.STAGE_1: 'stage1',
        CellType.STAGE_2: 'stage2',
        CellType.STAGE_3: 'stage3',
        CellType.MATURE: 'mature',
        CellType.SCARECROW: 'scarecrow',
    }

    # Типы клеток, которые используют текстуру грядки
    FARM_CELLS = frozenset({
        CellType.FARM_PLOT, CellType.STAGE_1, CellType.STAGE_2,
        CellType.STAGE_3, CellType.MATURE
    })

    def __init__(self, screen: pygame.Surface, texture_manager: TextureManager):
        self.screen = screen
        self.textures = texture_manager

    def draw(self, world: IWorld, camera: Camera) -> None:
        """
        Отрисовать мир
        """
        self.screen.fill(COLORS['BG'])

        start_col = max(0, camera.offset_x // CELL)
        end_col = min(world.cols, (camera.offset_x + camera.screen_w) // CELL + 1)
        start_row = max(0, camera.offset_y // CELL)
        end_row = min(world.rows, (camera.offset_y + camera.screen_h) // CELL + 1)

        # Собираем только видимые клетки
        visible_cells = []
        for y in range(start_row, end_row):
            for x in range(start_col, end_col):
                cell = world.get_cell(x, y)
                rect = camera.apply(x, y)
                visible_cells.append((cell, rect))

        for cell, rect in visible_cells:
            self._draw_background(cell, rect)
            
        for cell, rect in visible_cells:
            self._draw_object(cell, rect)

    def _draw_background(self, cell: CellType, rect: pygame.Rect) -> None:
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
        texture_name = self.OBJECT_TEXTURES.get(cell)
        if texture_name:
            texture = self.textures.get(texture_name)
            if texture:
                self.screen.blit(texture, rect)
