import pytest
from unittest.mock import MagicMock
from game.config import EventManager
from game.world import World

@pytest.fixture
def mock_world():
    """Создаем фейковый мир"""
    return MagicMock(spec=World)

@pytest.fixture
def mock_event_manager():
    return MagicMock(spec=EventManager)