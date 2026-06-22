from typing import Protocol

from game.config.enums import CellType, GameState


class IGridOccupant(Protocol):
    """Сущность, занимающая клетку"""

    @property
    def x(self) -> int:
        pass

    @property
    def y(self) -> int:
        pass

class IPushable(IGridOccupant, Protocol):
    """Сущность, с которой игрок имеет коллизию и может её толкнуть"""
    def push(self, dx: int, dy: int, world: "IWorld", npcs_map: dict) -> bool: 
        pass

class IProtector(IGridOccupant, Protocol):
    """Сущность, защищающая территорию """
    @property
    def protection_radius(self) -> int: 
        pass


class IWorld(Protocol):
    """
    Интерфейс игрового мир
    """

    @property
    def rows(self) -> int:
        pass

    @property
    def cols(self) -> int:
        pass

    @property
    def active_crops(self) -> set:
        pass

    def is_valid_position(self, x: int, y: int) -> bool:
        pass

    def get_cell(self, x: int, y: int) -> CellType:
        pass

    def set_cell(self, x: int, y: int, cell_type: CellType) -> bool:
        pass

    def get_plant_age(self, x: int, y: int) -> int:
        pass

    def set_plant_age(self, x: int, y: int, age: int) -> None:
        pass

    def reset_plant_age(self, x: int, y: int) -> None:
        pass

    def clear_cell(self, x: int, y: int) -> None:
        pass

    def destroy_crop(self, x: int, y: int) -> None:
        pass

    def register_protector(self, protector: IGridOccupant) -> None:
        pass

    def is_area_protected(self, x: int, y: int, default_radius: int) -> bool:
        pass

    def update_plants(self, growth_modifier: float = 1.0) -> None:
        pass

    def spread_forest(self, chance: float) -> None:
        pass

    def random_spawn(self, chance: float) -> None:
        pass

    def iter_cells(self):
        """Итерация по клеткам"""
        pass


class IStorage(Protocol):
    """
    Интерфейс хранилища ресурсов
    """

    @property
    def wood(self) -> int:
        pass

    @wood.setter
    def wood(self, value: int) -> None:
        pass

    @property
    def seeds(self) -> int:
        pass

    @seeds.setter
    def seeds(self, value: int) -> None:
        pass

    @property
    def coins(self) -> int:
        pass

    @coins.setter
    def coins(self, value: int) -> None:
        pass

    @property
    def has_hoe(self) -> bool:
        pass
    
    @property
    def has_hummer(self) -> bool:
        pass

    def get_inventory_str(self) -> str:
        pass


class IPlayer(Protocol):
    """
    Интерфейс игрока
    """

    @property
    def x(self) -> int:
        pass

    @property
    def y(self) -> int:
        pass

    @property
    def has_hoe(self) -> bool:
        pass

    @property
    def storage(self) -> IStorage:
        pass


class IEventManager(Protocol):
    """
    Интерфейс менеджера событий
    """

    def add(self, message: str, event_type: str = "info") -> None:
        pass


class IStateHandler(Protocol):
    """
    Интерфейс обработчика состояний
    """

    def __call__(self, state: GameState) -> None:
        """Изменить состояние игры"""
        pass
