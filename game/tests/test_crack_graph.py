import random

from game.core.weather.crack_graph import CrackGraphGenerator


def _fixed_rule(replacement: str):
    return lambda _rng: replacement


def test_expand_zero_iterations_returns_axiom():
    gen = CrackGraphGenerator()
    rng = random.Random(0)
    rules = {"F": _fixed_rule("FF")}

    result = gen._expand("F", rules, 0, rng)

    assert result == "F"


def test_expand_applies_rule_each_iteration():
    gen = CrackGraphGenerator()
    rng = random.Random(0)
    rules = {"F": _fixed_rule("FF")}

    result = gen._expand("F", rules, 3, rng)

    assert result == "FFFFFFFF"


def test_expand_preserves_brackets_and_turns():
    gen = CrackGraphGenerator()
    rng = random.Random(0)
    rules = {"F": _fixed_rule("F")}

    result = gen._expand("F[+F]F", rules, 1, rng)

    assert result == "F[+F]F"


def test_f_replacement_branch():
    gen = CrackGraphGenerator()
    rng = random.Random(0)
    rng.random = lambda: 0.1  # type: ignore[method-assign]

    result = gen._f_replacement(rng)

    assert result in ("F[+F]F", "F[-F]F")


def test_f_replacement_straight():
    gen = CrackGraphGenerator()
    rng = random.Random(0)
    rng.random = lambda: 0.9  # type: ignore[method-assign]

    result = gen._f_replacement(rng)

    assert result == "FF"


def test_interpret_single_f_produces_one_segment():
    gen = CrackGraphGenerator()
    rng = random.Random(42)

    segments = gen._interpret("F", (0.0, 0.0), 0.0, 100.0, root_id=0, rng=rng)

    assert len(segments) == 1
    assert segments[0]["start"] == (0.0, 0.0)
    assert segments[0]["end"] != segments[0]["start"]
    assert segments[0]["depth"] == 1
    assert segments[0]["root_id"] == 0


def test_interpret_branch_produces_three_segments():
    gen = CrackGraphGenerator()
    rng = random.Random(42)

    segments = gen._interpret("F[+F]F", (10.0, 10.0), 0.0, 50.0, root_id=3, rng=rng)

    assert len(segments) == 3
    assert all(seg["root_id"] == 3 for seg in segments)
    assert [seg["depth"] for seg in segments] == [1, 2, 2]


def test_interpret_increments_depth_along_main_line():
    gen = CrackGraphGenerator()
    rng = random.Random(42)

    segments = gen._interpret("FFFF", (0.0, 0.0), 0.0, 100.0, root_id=0, rng=rng)

    assert [seg["depth"] for seg in segments] == [1, 2, 3, 4]


def test_interpret_stack_returns_to_saved_position():
    gen = CrackGraphGenerator()
    rng = random.Random(7)

    segments = gen._interpret("F[+F]F", (0.0, 0.0), 0.0, 100.0, root_id=0, rng=rng)

    # После ] третий сегмент продолжается от точки ветвления, а не от конца боковой ветки.
    assert segments[2]["start"] == segments[0]["end"]


def test_interpret_skips_f_when_depth_limit_reached(monkeypatch):
    monkeypatch.setattr("game.core.weather.crack_graph.MAX_PREGEN_DEPTH", 0)

    gen = CrackGraphGenerator()
    rng = random.Random(0)

    segments = gen._interpret("F", (0.0, 0.0), 0.0, 100.0, root_id=0, rng=rng)

    assert segments == []


def test_generate_returns_segments_with_required_fields(monkeypatch):
    monkeypatch.setattr("game.core.weather.crack_graph.MAX_PREGEN_ROOTS", 2)

    gen = CrackGraphGenerator()
    segments = gen.generate(800, 600)

    assert len(segments) > 0
    for segment in segments:
        assert set(segment.keys()) == {"start", "end", "depth", "root_id"}
        assert len(segment["start"]) == 2
        assert len(segment["end"]) == 2


def test_generate_creates_segments_for_each_root(monkeypatch):
    monkeypatch.setattr("game.core.weather.crack_graph.MAX_PREGEN_ROOTS", 3)

    gen = CrackGraphGenerator()
    segments = gen.generate(800, 600)

    root_ids = {segment["root_id"] for segment in segments}

    assert root_ids == {0, 1, 2}


def test_expand_with_seeded_f_replacement_is_reproducible():
    gen = CrackGraphGenerator()
    rules = {"F": gen._f_replacement}

    rng_one = random.Random(123)
    rng_two = random.Random(123)

    first = gen._expand("F", rules, 2, rng_one)
    second = gen._expand("F", rules, 2, rng_two)

    assert first == second
    assert "F" in first
