from abc import ABC, abstractmethod



class State(ABC):
    """
    Базовый класс для состояний конечного автомата
    """

    @abstractmethod
    def enter(self, **kwargs) -> None:
        """Вход в состояние"""
        pass

    @abstractmethod
    def update(self) -> None:
        """Обновление"""
        pass

    @abstractmethod
    def exit(self) -> None:
        """Выход из состояния"""
        pass
