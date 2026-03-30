"""Базовый класс для команд."""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Tuple, Optional


class Command(ABC):
    """
    Абстрактная команда.
    
    Все команды должны наследовать этот класс и реализовать execute().
    """

    @abstractmethod
    def execute(self) -> Optional[Tuple[bool, str]]:
        """
        Выполнить команду.
        
        Returns:
            (успех, сообщение) или None если команда не требует результата
        """
        pass
