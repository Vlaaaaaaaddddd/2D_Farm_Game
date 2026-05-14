"""Конечный автомат (FSM)."""


class FSM:
    """
    Finite State Machine

    Управляет переключением между состояниями.
    """

    def __init__(self):
        self.states = {}
        self.current_state = None
        self._current_state_name = None

    def add_state(self, name: str, state) -> None:
        """
        Добавить состояние в автомат.

        Args:
            name: Название состояния (строка)
            state: Объект состояния (наследник State)
        """
        self.states[name] = state

    def has_state(self, name: str) -> bool:
        return name in self.states

    def set_state(self, name: str, **kwargs) -> None:
        """
        Переключиться на другое состояние.

        Args:
            name: Название нового состояния

        Raises:
            ValueError: если состояние с таким именем не зарегистрировано
        """
        if name not in self.states:
            raise ValueError(f"Состояние '{name}' не найдено")

        if self.current_state: 
            self.current_state.exit()

        self.current_state = self.states[name]
        self._current_state_name = name
        self.current_state.enter(**kwargs)

    def update(self) -> None:
        """
        Обновить текущее состояние.

        Вызывается каждый кадр в игровом цикле.
        """
        if self.current_state:
            self.current_state.update()

    @property
    def current_state_name(self) -> str | None:
        return self._current_state_name
