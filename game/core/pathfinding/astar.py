"""Алгоритм A* для поиска кратчайшего пути."""
import heapq
from typing import List, Tuple, Optional, Dict

from game.config.enums import CellType


class PathFinder:
    """
    Поиск пути алгоритмом A* 
    """

    def __init__(self, world):
        self.world = world

    def find_path(
        self,
        start: Tuple[int, int],
        end: Tuple[int, int]
    ) -> Optional[List[Tuple[int, int]]]:

        start_cell = self.world.get_cell(*start)
        end_cell = self.world.get_cell(*end)
        
        if start_cell == CellType.STONE or end_cell == CellType.STONE:
            return None

        open_set = []
        heapq.heappush(open_set, (0, start[0], start[1]))
        came_from: Dict[Tuple[int, int], Tuple[int, int]] = {}
        g_score: Dict[Tuple[int, int], int] = {start: 0}
        
        while open_set:
            # Достань точку с наименьшим f_score
            f, current_x, current_y = heapq.heappop(open_set)
            current = (current_x, current_y)

            # Если дошёл до цели - восстанови путь
            if current == end:
                return self._reconstruct_path(came_from, current)
            
            # Проверь 4 соседей
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                neighbor = (current_x + dx, current_y + dy)
                nx, ny = neighbor
            
                # проверки
                if not self.world.is_valid_position(nx, ny):
                    continue
                cell = self.world.get_cell(nx, ny)
                if cell == CellType.STONE:
                    continue

                tentative_g = g_score[current] + 1
                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    h = self._heuristic(neighbor, end)
                    f = tentative_g + h
                    heapq.heappush(open_set, (f, nx, ny))
        return None


    def _heuristic(self, a: Tuple[int, int], b: Tuple[int, int]) -> int:
        """
        A* - оценка расстояния между точками

        """
        # Формула: |x1-x2| + |y1-y2|
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def _reconstruct_path(
        self,
        came_from: Dict[Tuple[int, int], Tuple[int, int]],
        current: Tuple[int, int]
    ) -> List[Tuple[int, int]]:
        """
        Восстановить путь из словаря
        """
        path = [current]
        
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path