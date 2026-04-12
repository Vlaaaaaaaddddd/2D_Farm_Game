"""Алгоритм A* для поиска кратчайшего пути."""
import heapq
from typing import List, Tuple, Optional, Dict

from game.core.enums import CellType


class PathFinder:
    """
    Поиск пути алгоритмом A* (A-star).

    Находит кратчайший путь между двумя точками,
    обходя препятствия (камни, деревья и т.д.).

    Как работает A*:
    1. Берёт начальную точку
    2. Проверяет соседей (вверх, вниз, влево, вправо)
    3. Для каждого соседа считает:
       - g_score: расстояние от старта до этого соседа
       - h_score: эвристика (расстояние до цели по прямой)
       - f_score = g_score + h_score (общая оценка)
    4. Выбирает соседа с наименьшим f_score
    5. Повторяет, пока не дойдёт до цели
    """

    def __init__(self, world):
        """
        Инициализация.

        Args:
            world: Объект мира (World) — нужен для проверки клеток
        """
        self.world = world

    def find_path(
        self,
        start: Tuple[int, int],
        end: Tuple[int, int]
    ) -> Optional[List[Tuple[int, int]]]:
        """
        Найти кратчайший путь от start до end.

        Args:
            start: Начальная точка (x, y)
            end: Конечная точка (x, y)

        Returns:
            Список точек пути [(x1,y1), (x2,y2), ...] или None если путь не найден
        """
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

            # Если дошёл до цели — восстанови путь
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
        Эвристика A* — оценка расстояния между точками.

        Используем Manhattan distance (для движения по сетке без диагоналей).

        Args:
            a: Точка A (x, y)
            b: Точка B (x, y)

        Returns:
            Расстояние (целое число)
        """
        # Формула: |x1-x2| + |y1-y2|
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def _reconstruct_path(
        self,
        came_from: Dict[Tuple[int, int], Tuple[int, int]],
        current: Tuple[int, int]
    ) -> List[Tuple[int, int]]:
        """
        Восстановить путь из словаря came_from.

        Args:
            came_from: Кто привёл к каждой точке
            current: Конечная точка

        Returns:
            Список точек от старта до конца
        """
        path = [current]
        
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path