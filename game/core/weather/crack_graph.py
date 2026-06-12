import math
import random
from typing import TypedDict

from game.config import MAX_PREGEN_DEPTH, MAX_PREGEN_ROOTS


class CrackSegment(TypedDict):
    start: tuple[float, float]
    end: tuple[float, float]
    depth: int
    root_id: int


class CrackGraphGenerator:
    """Строит трещены в засуху"""

    def generate(self, width: int, height: int) -> list:
        segments = []
        rng = random.Random()

        def build_branch(
            sx: float,
            sy: float,
            angle: float,
            length: float,
            depth: int,
            root_id: int,
        ) -> None:
            if depth > MAX_PREGEN_DEPTH:
                return

            # Для естественности небольшие отклонения
            jitter = math.radians(rng.uniform(-15, 15))
            current_angle = angle + jitter

            # Новые координаты конца ветки
            nx = sx + math.cos(current_angle) * length
            ny = sy + math.sin(current_angle) * length
            # Кэшируем трещину
            segments.append({
                'start': (sx, sy),
                'end': (nx, ny),
                'depth': depth,
                'root_id': root_id
            })

            if depth < MAX_PREGEN_DEPTH:
                # С каждым шагом ветка становится короче
                next_length = length * rng.uniform(0.7, 0.9)

                build_branch(nx, ny, current_angle, next_length, depth + 1, root_id)
                # Разделение ветки
                if rng.random() < 0.65:
                    # Ветка отклоняется от 25 до 45 градусов
                    split_angle = math.radians(rng.uniform(25, 45))
                    # Направление отклонения
                    direction = 1 if rng.random() > 0.5 else -1
                    build_branch(
                        nx, ny,
                        current_angle + (split_angle * direction),
                        next_length * 0.8,
                        depth + 1,
                        root_id,
                    )

        for root_id in range(MAX_PREGEN_ROOTS):
            side = rng.choice(['top', 'bottom', 'left', 'right'])
            if side == 'top':
                start_x, start_y = rng.randint(0, width), 0
                base_angle = math.pi / 2
            elif side == 'bottom':
                start_x, start_y = rng.randint(0, width), height
                base_angle = -math.pi / 2
            elif side == 'left':
                start_x, start_y = 0, rng.randint(0, height)
                base_angle = 0
            else:
                start_x, start_y = width, rng.randint(0, height)
                base_angle = math.pi

            start_length = rng.uniform(100, 200)
            build_branch(start_x, start_y, base_angle, start_length, depth=1, root_id=root_id)

        return segments
