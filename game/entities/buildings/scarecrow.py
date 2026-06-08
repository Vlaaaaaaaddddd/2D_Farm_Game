class Scarecrow:
    """Пугало. Защищает грядки"""
    def __init__(self, x: int, y: int, radius: int = 3):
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