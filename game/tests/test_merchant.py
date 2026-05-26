import pytest
from game.entities.npc.merchant import Merchant
from unittest.mock import MagicMock

def test_merchant_initial_state(mock_world):
    mock_weather = MagicMock()
    merchant = Merchant(0, 0, mock_world, mock_weather)
    assert merchant.fsm.current_state_name == "sleep"

def test_merchant_wake_up_logic(mock_world):
    mock_weather = MagicMock()
    merchant = Merchant(0, 0, mock_world, mock_weather)
    merchant.fsm.set_state("idle")
    assert merchant.fsm.current_state_name == "idle"

    merchant.distance_to = MagicMock(return_value=0) # Игрок рядом
    success, _ = merchant.try_open_shop(MagicMock())
    
    assert success is True