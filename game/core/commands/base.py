"""Базовый класс для команд."""
from abc import ABC, abstractmethod
from typing import Optional, Tuple


class Command(ABC):
    """Абстрактная команда"""

    @abstractmethod
    def execute(self) -> Optional[Tuple[bool, str]]:
        """
        Выполнить команду
        """
        pass
