class CommandRegistry:
    """Реестр команд"""

    def __init__(self):
        self._commands = {}

    def register(
        self,
        key: str,
        command_factory,
    ) -> None:
        """Зарегистрировать команду"""
        self._commands[key] = command_factory

    def execute(self, key: str) -> tuple:
        """Выполнить команду"""
        factory = self._commands.get(key)
        if factory is None:
            return None

        command = factory()
        if command is None:
            return None

        return command.execute()

    def has_command(self, key: str) -> bool:
        """Проверить наличие команды"""
        return key in self._commands

    def clear(self) -> None:
        """Очистить все команды"""
        self._commands.clear()
