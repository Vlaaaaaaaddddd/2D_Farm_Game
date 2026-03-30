"""Интерфейсы (Protocol) для основных компонентов игры."""
from __future__ import annotations
from typing import Optional, Tuple, Protocol, runtime_checkable
from game.core.enums import CellType


@runtime_checkable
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


@runtime_checkable
class IPlayer(Protocol):
    """
    Интерфейс игрока.
    
    Определяет минимальный набор свойств и методов для взаимодействия с игроком.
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


@runtime_checkable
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


@runtime_checkable
class IEventManager(Protocol):
    """
    Интерфейс менеджера событий.
    """

    def add(self, message: str, event_type: str = "info") -> None:
        """Добавить событие."""
        ...


@runtime_checkable
class IStateHandler(Protocol):
    """
    Интерфейс обработчика состояний.
    """

    def __call__(self, state) -> None:
        """Изменить состояние игры."""
        ...
