from game.core.weather.markov_engine import MarkovEngine


def test_get_next_state_uses_transition_population_and_weights(monkeypatch):
    matrix = {
        ("sunny",): (["sunny", "rain"], [0.9, 0.1]),
    }
    engine = MarkovEngine(matrix, order=1)
    captured = {}

    def fake_choices(population, weights, k):
        captured["population"] = population
        captured["weights"] = weights
        captured["k"] = k
        return ["rain"]

    monkeypatch.setattr("game.core.weather.markov_engine.random.choices", fake_choices)

    state = engine.get_next_state(("sunny",))

    assert state == "rain"
    assert captured == {
        "population": ["sunny", "rain"],
        "weights": [0.9, 0.1],
        "k": 1,
    }


def test_predict_future_distribution_order_1():
    matrix = {
        ("A",): (["A", "B"], [0.7, 0.3]),
        ("B",): (["A", "B"], [0.4, 0.6]),
    }
    engine = MarkovEngine(matrix, order=1)

    distribution = engine.predict_future_distribution(("A",), steps=2)

    assert distribution == {"A": 0.61, "B": 0.39}


def test_predict_future_distribution_order_2():
    matrix = {
        ("A", "A"): (["A", "B"], [0.5, 0.5]),
        ("A", "B"): (["A", "B"], [1.0, 0.0]),
        ("B", "A"): (["A", "B"], [0.0, 1.0]),
        ("B", "B"): (["A", "B"], [0.0, 1.0]),
    }
    engine = MarkovEngine(matrix, order=2)

    distribution = engine.predict_future_distribution(("A", "A"), steps=1)

    assert distribution == {"A": 0.5, "B": 0.5}


def test_predict_future_distribution_validates_history_length():
    engine = MarkovEngine({("A",): (["A"], [1.0])}, order=1)

    try:
        engine.predict_future_distribution(("A", "B"), steps=1)
        assert False, "Expected ValueError"
    except ValueError:
        pass
