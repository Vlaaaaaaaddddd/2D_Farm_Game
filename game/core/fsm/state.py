"""Базовый интерфейс состояния FSM."""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.core.fsm.fsm import FSM


class State(ABC):
    """
    Базовый класс для состояний конечного автомата.

    Каждое состояние должно реализовать три метода:
    - enter: вызывается при входе в состояние
    - update: вызывается каждый кадр, пока активно состояние
    - exit: вызывается при выходе из состояния
    """

    @abstractmethod
    def enter(self, **kwargs) -> None:
        """Вызывается при входе в состояние."""
        ...

    @abstractmethod
    def update(self) -> None:
        """Вызывается каждый кадр."""
        ...

    @abstractmethod
    def exit(self) -> None:
        """Вызывается при выходе из состояния."""
        ...
