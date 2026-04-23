"""Конечный автомат (FSM)."""


class FSM:
    """
    Finite State Machine

    Управляет переключением между состояниями.
    """

    def __init__(self):
        self.states = {}
        self.current_state = None

    def add_state(self, name: str, state) -> None:
        """
        Добавить состояние в автомат.

        Args:
            name: Название состояния (строка)
            state: Объект состояния (наследник State)
        """
        self.states[name] = state

    def set_state(self, name: str) -> None:
        """
        Переключиться на другое состояние.

        Args:
            name: Название нового состояния

        Raises:
            ValueError: если состояние с таким именем не зарегистрировано
        """
        if name not in self.states:
            raise ValueError(f"Состояние '{name}' не найдено в FSM. Доступные состояния: {list(self.states.keys())}")

        if self.current_state: 
            self.current_state.exit()

        new_state = self.states[name]
        self.current_state = new_state
        self.current_state.enter()

    def update(self) -> None:
        """
        Обновить текущее состояние.

        Вызывается каждый кадр в игровом цикле.
        """
        if self.current_state:
            self.current_state.update()

    @property
    def current_state_name(self) -> str | None:
        """Получить название текущего состояния."""
        if self.current_state is None:
            return None
        for name, state in self.states.items():
            if state == self.current_state:
                return name
        return None
