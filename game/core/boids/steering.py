import math

class BoidSteering:
    def __init__(
        self,
        separation_radius: float = 3.0,
        perception_radius: float = 8.0,
        weight_separation: float = 1.5,
        weight_alignment: float = 0.5,
        weight_cohesion: float = 0.3,
    ):
        self.separation_radius = separation_radius
        self.perception_radius = perception_radius
        self.weight_separation = weight_separation
        self.weight_alignment = weight_alignment
        self.weight_cohesion = weight_cohesion  

    def separation(self, bird, flock: list) -> tuple: 
        """Отталкивает от соседей"""
        sx, sy = 0.0, 0.0
        for other in flock:
            if other is bird:
                continue
            dx = bird.x - other.x
            dy = bird.y - other.y
            dist = math.hypot(dx, dy)
            if 0 < dist < self.separation_radius:
                sx += dx / dist   # ед. вектор от соседа
                sy += dy / dist
        return sx, sy

    def cohesion(self, bird, flock: list) -> tuple:
        """Сплочение. Ищем центр масс"""
        xs, ys, count = 0.0, 0.0, 0
        for other in flock:
            if other is bird:
                continue
            dist = bird.distance_to(other)  # уже есть у NPC
            if dist < self.perception_radius:
                xs += other.x
                ys += other.y
                count += 1
        if count == 0:
            return 0.0, 0.0
        cx, cy = xs / count, ys / count
        return cx - bird.x, cy - bird.y

    def alignment(self, bird, flock: list) -> tuple:
        """Выравнивание. Высчитываем средний вектор направления"""
        ax, ay, count = 0.0, 0.0, 0
        for other in flock:
            if other is bird:
                continue
            if bird.distance_to(other) >= self.perception_radius:
                continue
            ax += getattr(other, "last_dx", 0)
            ay += getattr(other, "last_dy", 0)
            count += 1
        if count == 0:
            return 0.0, 0.0
        return ax / count, ay / count

    def combine(self, bird, flock: list) -> tuple:
        """Суммируем все силы"""
        sx, sy = self.separation(bird, flock)
        cx, cy = self.cohesion(bird, flock)
        ax, ay = self.alignment(bird, flock)

        fx = sx * self.weight_separation + cx * self.weight_cohesion + ax * self.weight_alignment
        fy = sy * self.weight_separation + cy * self.weight_cohesion + ay * self.weight_alignment
        return fx, fy


def clamp_boid_offset(value: float, limit: int) -> int:
    """Ограничивает смещение цели от boids"""
    return int(max(-limit, min(limit, round(value))))