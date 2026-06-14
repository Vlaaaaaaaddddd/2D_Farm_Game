from dataclasses import dataclass

from game.config import (
    MERCHANT_BOID_PERCEPTION_RADIUS,
    MERCHANT_BOID_SEPARATION_RADIUS,
    MERCHANT_BOID_WEIGHT_ALIGNMENT,
    MERCHANT_BOID_WEIGHT_COHESION,
    MERCHANT_BOID_WEIGHT_SEPARATION,
    MERCHANT_SPAWNS,
)
from game.core.boids import BirdFlock, BoidSteering
from game.entities.npc.merchant import Merchant


@dataclass
class MerchantGroup:
    merchants: list[Merchant]
    boids: BirdFlock

    @staticmethod
    def create(world, weather) -> "MerchantGroup":
        steering = BoidSteering(
            separation_radius=MERCHANT_BOID_SEPARATION_RADIUS,
            perception_radius=MERCHANT_BOID_PERCEPTION_RADIUS,
            weight_separation=MERCHANT_BOID_WEIGHT_SEPARATION,
            weight_alignment=MERCHANT_BOID_WEIGHT_ALIGNMENT,
            weight_cohesion=MERCHANT_BOID_WEIGHT_COHESION,
        )
        group = MerchantGroup(
            merchants=[Merchant(x, y, world, weather) for x, y in MERCHANT_SPAWNS],
            boids=BirdFlock(steering),
        )
        for merchant in group.merchants:
            merchant.group = group
        return group
