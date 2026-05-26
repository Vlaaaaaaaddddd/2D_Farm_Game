import pytest
from unittest.mock import MagicMock
from game.core.events import EventManager
from game.world import World

@pytest.fixture
def mock_world():
    """Возвращает фейковый мир, чтобы не загружать реальные ресурсы"""
    return MagicMock(spec=World)

@pytest.fixture
def mock_event_manager():
    return MagicMock(spec=EventManager)