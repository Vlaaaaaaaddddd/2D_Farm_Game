import random

import pygame

from game.config import COLORS, WeatherType
from game.core.weather.crack_graph import CrackGraphGenerator

class WeatherRenderer:
    """
    Отвечает за визуальное отображение погодных эффектов:
    дождя и засухи 
    """

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self._crack_segments = []  # Хранение дерева трещин
        self._crack_generator = CrackGraphGenerator()
        self._last_weather_state = None

    def draw(self, weather) -> None:
        width, height = self.screen.get_size()
        if weather.current_state == WeatherType.RAIN:
            self._last_weather_state = WeatherType.RAIN
            self._crack_segments.clear()
            self._draw_rain(width, height)
        elif weather.current_state == WeatherType.DROUGHT:
            self._draw_drought(width, height, weather.duration)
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
        self._crack_segments = self._crack_generator.generate(width, height)