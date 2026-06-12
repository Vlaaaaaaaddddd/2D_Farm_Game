import math
import random
from typing import TypedDict

from game.config import (
    CRACK_LSYSTEM_AXIOM,
    CRACK_LSYSTEM_EXPAND_ITERATIONS,
    MAX_PREGEN_DEPTH,
    MAX_PREGEN_ROOTS,
)

class CrackGraphGenerator:
    """Строит трещены в засуху"""

    def _f_replacement(self, rng) -> str:
        """Правила для F"""
        if rng.random() < 0.65:
            branch = '+' if rng.random() > 0.5 else '-'
            return f"F[{branch}F]F"
        return "FF"

    def _expand(self, axiom: str, rules: dict, iterations: int, rng) -> str:

        result = axiom
        for _ in range(iterations):
            parts = []
            for char in result:
                if char in rules:
                    parts.append(rules[char](rng))
                else:
                    parts.append(char)
            result = "".join(parts)
        return result

    def _interpret(
        self,
        commands: str,
        start: tuple[float, float],
        angle: float,
        length: float,
        root_id: int,
        rng,
    ) -> list:
        """
        F - шаг вперед
        +- - поворот
        [] - состояния
        """
        x, y = start
        depth = 1
        segments = []
        stack: list[tuple[float, float, float, float, int]] = []
        apply_branch_scale = False

        for char in commands:
            if char == 'F':
                if depth > MAX_PREGEN_DEPTH:
                    continue

                # Для естественности небольшие отклонения
                jitter = math.radians(rng.uniform(-15, 15))
                current_angle = angle + jitter

                nx = x + math.cos(current_angle) * length
                ny = y + math.sin(current_angle) * length

                segments.append({
                    'start': (x, y),
                    'end': (nx, ny),
                    'depth': depth,
                    'root_id': root_id,
                })

                x, y = nx, ny
                angle = current_angle
                length *= rng.uniform(0.7, 0.9)
                depth += 1

            elif char == '+':
                if apply_branch_scale:
                    length *= 0.8
                    apply_branch_scale = False
                angle += math.radians(rng.uniform(25, 45))

            elif char == '-':
                if apply_branch_scale:
                    length *= 0.8
                    apply_branch_scale = False
                angle -= math.radians(rng.uniform(25, 45))

            elif char == '[':
                stack.append((x, y, angle, length, depth))
                apply_branch_scale = True

            elif char == ']':
                if stack:
                    x, y, angle, length, depth = stack.pop()
                apply_branch_scale = False

        return segments

    def generate(self, width: int, height: int) -> list:
        segments = []
        rng = random.Random()
        rules = {'F': self._f_replacement}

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
            commands = self._expand(CRACK_LSYSTEM_AXIOM, rules, CRACK_LSYSTEM_EXPAND_ITERATIONS, rng)
            root_segments = self._interpret(
                commands,
                (start_x, start_y),
                base_angle,
                start_length,
                root_id,
                rng,
            )
            segments.extend(root_segments)

        return segments
