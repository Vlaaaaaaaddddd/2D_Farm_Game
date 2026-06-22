from game.config.enums import CellType
from game.entities.player.player import Player


def test_player_save_includes_selected_building():
    player = Player(10, 20)
    player.selected_building = CellType.SCARECROW

    data = player.to_dict()

    assert data["selected_building"] == "SCARECROW"


def test_player_load_restores_selected_building():
    player = Player(0, 0)
    player.from_dict({
        "position": {"x": 5, "y": 7},
        "inventory": {
            "wood": 1,
            "seeds": 2,
            "coins": 3,
            "tools": {"hoe": True, "hummer": False},
        },
        "selected_building": "FARM_PLOT",
    })

    assert player.x == 5
    assert player.y == 7
    assert player.selected_building == CellType.FARM_PLOT


def test_player_load_without_selected_building_defaults_to_none():
    player = Player(0, 0)
    player.from_dict({
        "position": {"x": 1, "y": 2},
        "inventory": {
            "wood": 0,
            "seeds": 0,
            "coins": 0,
            "tools": {"hoe": False, "hummer": False},
        },
    })

    assert player.selected_building is None
