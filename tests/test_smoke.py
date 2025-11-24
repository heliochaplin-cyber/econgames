"""Minimal smoke test to keep CI green until real strategies implemented."""

from econgames import MonteCarloSimulator, NormalFormGame, RandomStrategy


def test_smoke() -> None:
    game = NormalFormGame.prisoners_dilemma()
    sim = MonteCarloSimulator(game, RandomStrategy(), RandomStrategy(), rounds=10)
    stats = sim.summary()
    assert "p1_mean" in stats and "p2_mean" in stats
