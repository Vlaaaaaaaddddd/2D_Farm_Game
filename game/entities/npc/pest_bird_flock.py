from dataclasses import dataclass

from game.config import (
    BIRD_BOID_PERCEPTION_RADIUS,
    BIRD_BOID_SEPARATION_RADIUS,
    BIRD_BOID_WEIGHT_ALIGNMENT,
    BIRD_BOID_WEIGHT_COHESION,
    BIRD_BOID_WEIGHT_SEPARATION,
    BIRD_SPAWNS,
)
from game.core.boids import BirdFlock, BoidSteering
from game.entities.npc.pest_bird import PestBird


@dataclass
class PestBirdFlock:
    birds: list[PestBird]
    boids: BirdFlock

    def to_dict(self) -> list:
        return [bird.to_dict() for bird in self.birds]

    def from_dict(self, data_list: list) -> None:
        for bird, data in zip(self.birds, data_list):
            bird.from_dict(data)

    @staticmethod # нужен, чтобы метод можно было применить до появления стаи
    def create(world, weather, sound_manager) -> "PestBirdFlock":
        steering = BoidSteering(
            separation_radius=BIRD_BOID_SEPARATION_RADIUS,
            perception_radius=BIRD_BOID_PERCEPTION_RADIUS,
            weight_separation=BIRD_BOID_WEIGHT_SEPARATION,
            weight_alignment=BIRD_BOID_WEIGHT_ALIGNMENT,
            weight_cohesion=BIRD_BOID_WEIGHT_COHESION,
        )
        flock = PestBirdFlock(
            birds=[
                PestBird(x, y, world, weather, sound_manager=sound_manager)
                for x, y in BIRD_SPAWNS
            ],
            boids=BirdFlock(steering),
        )
        for bird in flock.birds:
            bird.flock = flock
        return flock
