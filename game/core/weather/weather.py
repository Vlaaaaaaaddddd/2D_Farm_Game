import random
from typing import TYPE_CHECKING
from game.config.enums import WeatherType
from game.config.settings import WEATHER_MODIFIERS, WEATHER_SPEED_MODIFIERS, WEATHER_TRANSITIONS
from game.config.errors import Messages
from game.core.weather.markov_engine import MarkovEngine

if TYPE_CHECKING:
    from game.core.interfaces import IEventManager

class WeatherSystem:
    """Менеджер погоды
    Использует цепи Маркова"""
    def __init__(self, event_manager: 'IEventManager'):
        self.event_manager = event_manager
        self.engine = MarkovEngine(WEATHER_TRANSITIONS, order=2)

        self.current_state = WeatherType.STANDARD
        self._history: tuple[WeatherType, WeatherType] = (WeatherType.STANDARD, WeatherType.STANDARD)

        self._current_duration = 1

    def to_dict(self) -> dict:
        return {
            "current_state": self.current_state.name,
            "history": [state.name for state in self._history],
            "current_duration": self._current_duration
        }

    def from_dict(self, data: dict) -> None:
        self.current_state = WeatherType[data["current_state"]]
        self._history = tuple(WeatherType[name] for name in data["history"])
        self._current_duration = data["current_duration"]

    @property
    def growth_modifier(self) -> float:
        return WEATHER_MODIFIERS[self.current_state]

    @property
    def speed_modifier(self) -> float:
        return WEATHER_SPEED_MODIFIERS[self.current_state]

    @property
    def current_weather(self) -> WeatherType:
        return self.current_state

    @property
    def duration(self) -> int:
        return self._current_duration

    def update(self) -> None:
        new_state = self.engine.get_next_state(self._history)

        if new_state == self.current_state:
            self._current_duration += 1
        else:
            self._current_duration = 1
        
        if new_state != self.current_state:
            self.current_state = new_state
            self._notify_change()
            
        self._history = (self._history[1], new_state)

    def _notify_change(self) -> None:
        messages = {
            WeatherType.STANDARD: Messages.WEATHER_STANDARD,
            WeatherType.RAIN: Messages.WEATHER_RAIN,
            WeatherType.DROUGHT: Messages.WEATHER_DROUGHT,
        }
        self.event_manager.add(messages[self.current_state], "info")
        