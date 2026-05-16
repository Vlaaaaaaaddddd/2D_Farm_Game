"""Реестр команд для регистрации и выполнения действий."""
from typing import Dict, Callable, Optional, Tuple
from game.core.commands.base import Command


class CommandRegistry:
    """
    Реестр команд
    """

    def __init__(self):
        self._commands: Dict[str, Callable[[], Optional[Command]]] = {}

    def register(
        self,
        key: str,
        command_factory: Callable[[], Optional[Command]]
    ) -> None:
        """
        Зарегистрировать команду
        """
        self._commands[key] = command_factory

    def execute(self, key: str) -> Optional[Tuple[bool, str]]:
        """
        Выполнить команду по ключу
        """
        factory = self._commands.get(key)
        if factory is None:
            return None

        command = factory()
        if command is None:
            return None

        return command.execute()

    def has_command(self, key: str) -> bool:
        """Проверить наличие команды по ключу"""
        return key in self._commands

    def clear(self) -> None:
        """Очистить все команды"""
        self._commands.clear()
