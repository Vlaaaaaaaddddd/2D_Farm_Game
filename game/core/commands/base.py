from abc import ABC, abstractmethod

class Command(ABC):
    """Абстрактная команда"""

    @abstractmethod
    def execute(self) -> tuple:
        """
        Выполнить команду
        """
        pass
