from game.core.boids.steering import BoidSteering

class BirdFlock:
    def __init__(self, steering = None):
        self.steering = steering or BoidSteering()

    def offset_for(self, bird, members: list) -> tuple[float, float]:
        """Смещение цели для одной птицы"""
        if len(members) < 2:
            return 0.0, 0.0
        return self.steering.combine(bird, members)

    def apply(self, birds: list) -> None:
        if len(birds) < 2:
            return

        occupied = {}
        for bird in birds:
            key = (bird.x, bird.y)
            if key in occupied:
                self._nudge_apart(bird, occupied[key])
            else:
                occupied[key] = bird

    def _nudge_apart(self, bird, other) -> None:
        state = bird.fsm.current_state
        if hasattr(state, "reset_movement"):
            state.reset_movement()
        if bird.fsm.has_state("walk"):
            bird.fsm.set_state("walk")