from game.config.settings import SCARECROW_PROTECTION_RADIUS


class Scarecrow:
    """Пугало. Защищает грядки"""

    def __init__(self, x: int, y: int, radius: int = SCARECROW_PROTECTION_RADIUS):
        self._x = x
        self._y = y
        self.radius = radius

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def protection_radius(self) -> int:
        return self.radius
