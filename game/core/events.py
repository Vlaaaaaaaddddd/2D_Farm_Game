"""Система игровых событий."""
from __future__ import annotations
from dataclasses import dataclass
from time import time
from typing import Literal


@dataclass
class GameEvent:
    """Игровое событие."""
    message: str
    event_type: Literal["info", "success", "error"]
    created_at: float


class EventManager:
    """Менеджер событий игры."""

    def __init__(self, max_events: int = 5, display_time: float = 3.0):
        """
        Инициализация менеджера событий.

        Args:
            max_events: Максимальное количество хранимых событий
            display_time: Время отображения события в секундах
        """
        self.events: list[GameEvent] = []
        self.max_events = max_events
        self.display_time = display_time

    def add(self, message: str, event_type: str = "info") -> None:
        """
        Добавить событие.

        Args:
            message: Текст сообщения
            event_type: Тип события (info, success, error)
        """
        event = GameEvent(message, event_type, time())
        self.events.append(event)

        # Храним только последние N событий
        if len(self.events) > self.max_events:
            self.events.pop(0)

    def get_active(self) -> list[GameEvent]:
        """Получить активные (не истёкшие) события."""
        now = time()
        return [
            e for e in self.events
            if now - e.created_at < self.display_time
        ]

    def clear_old(self) -> None:
        """Очистить старые события."""
        now = time()
        self.events = [
            e for e in self.events
            if now - e.created_at < self.display_time
        ]
