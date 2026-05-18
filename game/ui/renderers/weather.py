import random
import pygame

from game.core.enums import WeatherType
from game.core.constants import COLORS, MAX_PREGEN_DEPTH, MAX_PREGEN_ROOTS

class WeatherRenderer:
    """
    Отвечает за визуальное отображение погодных эффектов:
    дождя и засухи 
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self._crack_segments = [] # Хранение дерева трещин
        self._last_weather_state = None

    def draw(self, weather) -> None:
        width, height = self.screen.get_size()
        if weather.current_state == WeatherType.RAIN:
            self._last_weather_state = WeatherType.RAIN
            self._crack_segments.clear()
            self._draw_rain(width, height)
        elif weather.current_state == WeatherType.DROUGHT:
            duration = getattr(weather, '_current_duration', 1)
            self._draw_drought(width, height, duration)
        else:
            self._last_weather_state = weather.current_state
            self._crack_segments.clear()

    def _draw_rain(self, width: int, height: int) -> None:
        rain_overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        rain_overlay.fill(COLORS['WEATHER_RAIN_OVERLAY'])
        self.screen.blit(rain_overlay, (0, 0))

        for _ in range(50):
            x = random.randint(0, width)
            y = random.randint(0, height)
            length = random.randint(12, 24)
            pygame.draw.line(
                self.screen, 
                COLORS['WEATHER_RAIN_DROP'], 
                (x, y), 
                (x - 2, y + length), 
                2
            )

    def _draw_drought(self, width: int, height: int, duration: int) -> None:
        drought_overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        drought_overlay.fill(COLORS['WEATHER_DROUGHT_OVERLAY'])
        self.screen.blit(drought_overlay, (0, 0))

        if self._last_weather_state != WeatherType.DROUGHT or not self._crack_segments:
            self._generate_full_crack_graph(width, height)
            self._last_weather_state = WeatherType.DROUGHT

        max_visible_depth = duration + 1
        num_visible_roots = 4 + duration

        for segment in self._crack_segments:
            # Проверка только тех трещин, до которых дошли
            if segment['root_id'] < num_visible_roots and segment['depth'] <= max_visible_depth:
                thickness = max(1, (max_visible_depth + 1) - segment['depth'])

                pygame.draw.line(
                    self.screen,
                    COLORS['WEATHER_DROUGHT_CRACK'],
                    segment['start'],
                    segment['end'],
                    thickness
                )
    def _generate_full_crack_graph(self, width: int, height: int) -> None:
        self._crack_segments.clear()
        rng = random.Random()
        center_x, center_y = width // 2, height // 2

        def build_branch(sx: int, sy: int, depth: int, root_id: int)-> None:
            if depth > MAX_PREGEN_DEPTH:
                return
            to_center_x = center_x - sx
            to_center_y = center_y - sy
            step_factor = 0.20
            noise_range = max(10, 50 - depth * 8)
            nx = int(sx + to_center_x * step_factor + rng.randint(-noise_range, noise_range))
            ny = int(sy + to_center_y * step_factor + rng.randint(-noise_range, noise_range))

            # Кэшируем трещину
            self._crack_segments.append({
                'start': (sx, sy),
                'end': (nx, ny),
                'depth': depth,
                'root_id': root_id
            })

            if depth < MAX_PREGEN_DEPTH:
                build_branch(nx, ny, depth + 1, root_id)
                if rng.random() < 0.65:
                    build_branch(nx, ny, depth + 1, root_id)

        for root_id in range(MAX_PREGEN_ROOTS):
            side = rng.choice(['top', 'bottom', 'left', 'right'])
            if side == 'top':
                start_x, start_y = rng.randint(0, width), 0
            elif side == 'bottom':
                start_x, start_y = rng.randint(0, width), height
            elif side == 'left':
                start_x, start_y = 0, rng.randint(0, height)
            else:
                start_x, start_y = width, rng.randint(0, height)

            build_branch(start_x, start_y, depth=1, root_id=root_id)