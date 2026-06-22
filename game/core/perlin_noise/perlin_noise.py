import math
import random

class PerlinNoise:
    def __init__(self):
        # Таблица перестановок 
        self.p = list(range(256))
        random.shuffle(self.p)
        # Дублируем друг за другом. Оптимизация, чтобы не брать по модулю
        self.p += self.p

    def _fade(self, t: float) -> float:
        """
        Сглаживание
        Использует схему Горнера для оптимизации
        """
        return t * t * t * (t * (t * 6 - 15) + 10)

    def _lerp(self, t: float, a: float, b: float) -> float:
        """Линейная интерполяция"""
        return a + t * (b - a)
    def _gradient(self, hash_value: int, x: float, y: float) -> float:
        # Упрощение скалярного произведения для сетки 
        h = hash_value & 3
        u = x if h<2 else y
        v = y if h<2 else x
        return (u if (h&1)==0 else -u) + (v if (h&2)==0 else -v)

    def _noise(self, x: float, y: float) -> float:
        """Базовый шум для одной октавы"""
        # Округление координат
        X = int(math.floor(x)) & 255
        Y = int(math.floor(y)) & 255

        # Удаленность от левого нижнего угла
        xf = x - math.floor(x)
        yf = y - math.floor(y)

        u = self._fade(xf) # Сглаживание для x
        v = self._fade(yf) # Сглаживание для yЫ

        # Получаем уникальные значения для четырех углов
        aa = self.p[self.p[X] + Y] #Хеш левого нижнего угла
        ab = self.p[self.p[X] + Y + 1]
        ba = self.p[self.p[X + 1] + Y] #Хеш правого нижнего угла
        bb = self.p[self.p[X + 1] + Y + 1]

        # Склеиваем углы и стороны
        x1 = self._lerp(u, self._gradient(aa, xf, yf), self._gradient(ba, xf - 1, yf))
        x2 = self._lerp(u, self._gradient(ab, xf, yf - 1), self._gradient(bb, xf - 1, yf - 1))
        
        return self._lerp(v, x1, x2)

    def generate(self, x: float, y: float, octaves: int = 1, persistence: float = 0.5, lacunarity: float = 2.0) -> float:
        total = 0.0
        frequency = 1.0
        amplitude = 1.0
        max_value = 0.0  # Для нормализации результата

        for _ in range(octaves):
            total += self._noise(x * frequency, y * frequency) * amplitude
            max_value += amplitude
            amplitude *= persistence
            frequency *= lacunarity

        return total / max_value


