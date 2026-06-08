"""Интерфейсы (Protocol) для основных компонентов игры."""
from typing import Iterator, Optional, Protocol, Tuple

from game.config.enums import CellType, GameState


class IGridOccupant(Protocol):
    """Сущность, занимающая одну клетку сетки (например NPC для коллизии с игроком)."""

    @property
    def x(self) -> int:
        """Клетка X."""
        ...

    @property
    def y(self) -> int:
        """Клетка Y."""
        ...

class IPushable(IGridOccupant, Protocol):
    """Сущность, с которой игрок имеет коллизию и может её толкнуть"""
    def push(self, dx: int, dy: int, world: "IWorld") -> bool: ...

class IProtector(IGridOccupant, Protocol):
    """Сущность, защищающая территорию (например, пугало)."""
    @property
    def protection_radius(self) -> int: ...


class IWorld(Protocol):
    """
    Интерфейс игрового мира.

    Позволяет зависеть от абстракции мира, а не конкретной реализации.
    """

    def is_valid_position(self, x: int, y: int) -> bool:
        """Проверить корректность позиции."""
        ...

    def get_cell(self, x: int, y: int) -> Optional[CellType]:
        """Получить тип клетки."""
        ...

    def set_cell(self, x: int, y: int, cell_type: CellType) -> bool:
        """Установить тип клетки."""
        ...

    def get_plant_age(self, x: int, y: int) -> int:
        """Получить возраст растения."""
        ...

    def set_plant_age(self, x: int, y: int, age: int) -> None:
        """Установить возраст растения."""
        ...

    def reset_plant_age(self, x: int, y: int) -> None:
        """Сбросить возраст растения."""
        ...

    def iter_cells(self) -> Iterator[Tuple[int, int, CellType]]:
        """Итерация по клеткам (x, y, тип)."""
        ...


class IStorage(Protocol):
    """
    Интерфейс хранилища ресурсов.

    Используется системами крафта и торговли.
    """

    @property
    def wood(self) -> int:
        """Количество дерева."""
        ...

    @wood.setter
    def wood(self, value: int) -> None:
        ...

    @property
    def seeds(self) -> int:
        """Количество семян."""
        ...

    @seeds.setter
    def seeds(self, value: int) -> None:
        ...

    @property
    def coins(self) -> int:
        """Количество монет."""
        ...

    @coins.setter
    def coins(self, value: int) -> None:
        ...

    @property
    def has_hoe(self) -> bool:
        """Проверить наличие мотыги."""
        ...

    def get_inventory_str(self) -> str:
        """Строка инвентаря для HUD."""
        ...


class IPlayer(Protocol):
    """
    Интерфейс игрока.

    Минимальный набор для движения, отрисовки и HUD.
    """

    @property
    def x(self) -> int:
        """Позиция X."""
        ...

    @property
    def y(self) -> int:
        """Позиция Y."""
        ...

    @property
    def has_hoe(self) -> bool:
        """Проверить наличие мотыги."""
        ...

    @property
    def storage(self) -> IStorage:
        """Ресурсы и инструменты."""
        ...


class IEventManager(Protocol):
    """
    Интерфейс менеджера событий.
    """

    def add(self, message: str, event_type: str = "info") -> None:
        """Добавить событие."""
        ...


class IStateHandler(Protocol):
    """
    Интерфейс обработчика состояний.
    """

    def __call__(self, state: GameState) -> None:
        """Изменить состояние игры."""
        ...
