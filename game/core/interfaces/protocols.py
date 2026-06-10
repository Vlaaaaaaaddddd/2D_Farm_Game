"""Интерфейсы (Protocol) для основных компонентов игры."""
from typing import Iterator, Optional, Protocol, Tuple

from game.config.enums import CellType, GameState


class IGridOccupant(Protocol):
    """Сущность, занимающая клетку"""

    @property
    def x(self) -> int:
        ...

    @property
    def y(self) -> int:
        ...

class IPushable(IGridOccupant, Protocol):
    """Сущность, с которой игрок имеет коллизию и может её толкнуть"""
    def push(self, dx: int, dy: int, world: "IWorld", npcs_map: dict) -> bool: ...

class IProtector(IGridOccupant, Protocol):
    """Сущность, защищающая территорию """
    @property
    def protection_radius(self) -> int: ...


class IWorld(Protocol):
    """
    Интерфейс игрового мир
    """

    @property
    def rows(self) -> int:
        ...

    @property
    def cols(self) -> int:
        ...

    @property
    def active_crops(self) -> set[tuple[int, int]]:
        ...

    def is_valid_position(self, x: int, y: int) -> bool:
        ...

    def get_cell(self, x: int, y: int) -> Optional[CellType]:
        ...

    def set_cell(self, x: int, y: int, cell_type: CellType) -> bool:
        ...

    def get_plant_age(self, x: int, y: int) -> int:
        ...

    def set_plant_age(self, x: int, y: int, age: int) -> None:
        ...

    def reset_plant_age(self, x: int, y: int) -> None:
        ...

    def clear_cell(self, x: int, y: int) -> None:
        ...

    def destroy_crop(self, x: int, y: int) -> None:
        ...

    def register_protector(self, protector: IGridOccupant) -> None:
        ...

    def is_area_protected(self, x: int, y: int, default_radius: int) -> bool:
        ...

    def update_plants(self, growth_modifier: float = 1.0) -> None:
        ...

    def spread_forest(self, chance: float) -> None:
        ...

    def random_spawn(self, chance: float) -> None:
        ...

    def iter_cells(self) -> Iterator[Tuple[int, int, CellType]]:
        """Итерация по клеткам"""
        ...


class IStorage(Protocol):
    """
    Интерфейс хранилища ресурсов
    """

    @property
    def wood(self) -> int:
        ...

    @wood.setter
    def wood(self, value: int) -> None:
        ...

    @property
    def seeds(self) -> int:
        ...

    @seeds.setter
    def seeds(self, value: int) -> None:
        ...

    @property
    def coins(self) -> int:
        ...

    @coins.setter
    def coins(self, value: int) -> None:
        ...

    @property
    def has_hoe(self) -> bool:
        ...
    
    @property
    def has_hummer(self) -> bool:
        ...

    def get_inventory_str(self) -> str:
        ...


class IPlayer(Protocol):
    """
    Интерфейс игрока
    """

    @property
    def x(self) -> int:
        ...

    @property
    def y(self) -> int:
        ...

    @property
    def has_hoe(self) -> bool:
        ...

    @property
    def storage(self) -> IStorage:
        ...


class IEventManager(Protocol):
    """
    Интерфейс менеджера событий
    """

    def add(self, message: str, event_type: str = "info") -> None:
        ...


class IStateHandler(Protocol):
    """
    Интерфейс обработчика состояний
    """

    def __call__(self, state: GameState) -> None:
        """Изменить состояние игры"""
        ...
