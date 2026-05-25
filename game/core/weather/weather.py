import random
from typing import TYPE_CHECKING
from game.core.enums import WeatherType
from game.config.settings import WEATHER_MODIFIERS, WEATHER_SPEED_MODIFIERS, WEATHER_TRANSITIONS
from game.core.errors import Messages
if TYPE_CHECKING:
    from game.core.interfaces import IEventManager
class WeatherSystem:
    """Менеджер погоды
    Использует цепи Маркова"""
    def __init__(self, event_manager: 'IEventManager'):
        self.current_state = WeatherType.STANDARD
        self.event_manager = event_manager
        self._transitions = WEATHER_TRANSITIONS
        self._current_duration = 1

    @property
    def growth_modifier(self) -> float:
        return WEATHER_MODIFIERS[self.current_state]

    @property
    def speed_modifier(self) -> float:
        return WEATHER_SPEED_MODIFIERS[self.current_state]

    @property
    def current_weather(self) -> WeatherType:
        return self.current_state

    def update(self) -> None:
        """Обновляет погоду по вероятности"""
        population, weights = self._transitions[self.current_state]
        modified_weights = list(weights) # Копия, чтобы при изменениях не запороть конфиг

        # Усталость погоды. С каждым днем уменьшаем вероятность на 15%
        fatigue_penalty = max(0.0, 1.0 - (self._current_duration - 1) * 0.15)

        if self.current_state in population:
            current_idx = population.index(self.current_state)
            modified_weights[current_idx] = weights[current_idx] * fatigue_penalty
        
        new_state = random.choices(population, modified_weights, k=1)[0]
        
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
        