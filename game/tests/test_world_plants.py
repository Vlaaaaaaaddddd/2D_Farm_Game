from game.config import GROWTH_TIME, STAGE_2_AGE, STAGE_3_AGE
from game.config.enums import CellType
from game.world.world import World


class ConstantNoise:
    def __init__(self):
        pass

    def generate(self, x: float, y: float, **kwargs) -> float:
        return 0.0


def test_plants_grow_through_stages(monkeypatch):
    monkeypatch.setattr("game.world.world.PerlinNoise", lambda: ConstantNoise())
    world = World()

    x, y = 1, 1
    world.set_cell(x, y, CellType.STAGE_1)
    world.set_plant_age(x, y, 0)

    world.update_plants(growth_modifier=1.0)
    assert world.get_cell(x, y) == CellType.STAGE_1

    world.set_plant_age(x, y, STAGE_2_AGE)
    world.update_plants(growth_modifier=1.0)
    assert world.get_cell(x, y) == CellType.STAGE_2

    world.set_plant_age(x, y, STAGE_3_AGE)
    world.update_plants(growth_modifier=1.0)
    assert world.get_cell(x, y) == CellType.STAGE_3

    world.set_plant_age(x, y, GROWTH_TIME)
    world.update_plants(growth_modifier=1.0)
    assert world.get_cell(x, y) == CellType.MATURE

