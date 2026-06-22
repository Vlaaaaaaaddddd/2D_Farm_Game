class FSM:
    """
    Finite State Machine
    Переключает состояния
    """

    def __init__(self):
        self.states = {}
        self.current_state = None
        self._current_state_name = None

    def add_state(self, name: str, state) -> None:
        self.states[name] = state

    def has_state(self, name: str) -> bool:
        return name in self.states

    def set_state(self, name: str, **kwargs) -> None:
        if name not in self.states:
            raise ValueError(f"Состояние '{name}' не найдено")

        if self.current_state: 
            self.current_state.exit()

        self.current_state = self.states[name]
        self._current_state_name = name
        self.current_state.enter(**kwargs)

    def update(self) -> None:
        if self.current_state:
            self.current_state.update()

    @property
    def current_state_name(self) -> str:
        return self._current_state_name
