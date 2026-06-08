import pytest

from game.core.perlin_noise import PerlinNoise


@pytest.fixture
def deterministic_perlin(monkeypatch):
    """Фиксирует таблицу перестановок для воспроизводимых результатов."""
    monkeypatch.setattr(
        "game.core.perlin_noise.perlin_noise.random.shuffle",
        lambda permutation: None,
    )
    return PerlinNoise(seed=42)


def test_generate_is_deterministic_for_same_coordinates(deterministic_perlin):
    noise = deterministic_perlin

    first = noise.generate(1.5, 2.5, octaves=4, persistence=0.8, lacunarity=5.0)
    second = noise.generate(1.5, 2.5, octaves=4, persistence=0.8, lacunarity=5.0)

    assert first == second


def test_generate_returns_values_in_normalized_range(deterministic_perlin):
    noise = deterministic_perlin
    values = [
        noise.generate(x / 4.0, y / 4.0, octaves=4, persistence=0.8, lacunarity=5.0)
        for y in range(20)
        for x in range(20)
    ]

    assert all(-1.0 <= value <= 1.0 for value in values)
    assert len(set(round(value, 6) for value in values)) > 1


def test_generate_is_smooth_between_nearby_points(deterministic_perlin):
    noise = deterministic_perlin
    left = noise.generate(10.0, 10.0, octaves=4, persistence=0.8, lacunarity=5.0)
    right = noise.generate(10.1, 10.0, octaves=4, persistence=0.8, lacunarity=5.0)

    assert abs(left - right) < 0.5


def test_octaves_change_output(deterministic_perlin):
    noise = deterministic_perlin

    single_octave = noise.generate(3.7, 7.3, octaves=1, persistence=0.8, lacunarity=5.0)
    multi_octave = noise.generate(3.7, 7.3, octaves=4, persistence=0.8, lacunarity=5.0)

    assert single_octave != multi_octave


def test_different_permutation_tables_produce_different_values(monkeypatch):
    monkeypatch.setattr(
        "game.core.perlin_noise.perlin_noise.random.shuffle",
        lambda permutation: None,
    )
    first_noise = PerlinNoise(seed=1)

    def rotate_shuffle(permutation):
        permutation.append(permutation.pop(0))

    monkeypatch.setattr(
        "game.core.perlin_noise.perlin_noise.random.shuffle",
        rotate_shuffle,
    )
    second_noise = PerlinNoise(seed=2)

    assert first_noise.generate(5.2, 5.8) != second_noise.generate(5.2, 5.8)
