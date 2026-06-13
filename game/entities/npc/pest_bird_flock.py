from dataclasses import dataclass

from game.config import BIRD_SPAWNS
from game.core.boids import BirdFlock
from game.entities.npc.pest_bird import PestBird


@dataclass
class PestBirdFlock:
    birds: list[PestBird]
    boids: BirdFlock
    @staticmethod
    def create(world, weather) -> "PestBirdFlock":
        flock = PestBirdFlock(
            birds=[PestBird(x, y, world, weather) for x, y in BIRD_SPAWNS],
            boids=BirdFlock(),
        )
        for bird in flock.birds:
            bird.flock = flock
        return flock
