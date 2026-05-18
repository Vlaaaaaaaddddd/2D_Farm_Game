import random
from typing import TYPE_CHECKING
from game.core.enums import WeatherType
from game.config.settings import WEATHER_MODIFIERS, WEATHER_TRANSITIONS
from game.core.errors import Messages
if TYPE_CHECKING:
    from game.core.interfaces import IEventManager
class WeatherSystem:
    """Менеджер погоды
    Использует цепи Маркова"""
    def __init__(self, event_manager: 'IEventManager'):
        self.current_state = WeatherType.STANDARD
        self.event_manager = event_manager
        self._modifiers = WEATHER_MODIFIERS
        self._transitions = WEATHER_TRANSITIONS
        self._current_duration = 1

    @property
    def growth_modifier(self) -> float:
        """Получить текущий модификатор"""
        return self._modifiers[self.current_state]
    
    def update(self) -> None:
        """Обновляет погоду по вероятности"""
        population, weights = self._transitions[self.current_state]
        
        new_state = random.choices(population, weights=weights, k=1)[0]
        
        if new_state == self.current_state:
            self._current_duration += 1
        else:
            self.current_state = new_state
            self._current_duration = 1
            self._notify_change()

    def _notify_change(self) -> None:
        messages = {
            WeatherType.STANDARD: Messages.WEATHER_STANDARD,
            WeatherType.RAIN: Messages.WEATHER_RAIN,
            WeatherType.DROUGHT: Messages.WEATHER_DROUGHT,
        }
        self.event_manager.add(messages[self.current_state], "info")
        