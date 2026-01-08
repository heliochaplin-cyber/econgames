from __future__ import annotations

import random
from typing import Callable, List, Tuple

import numpy as np
import pandas as pd

from .game import NormalFormGame
from .strategies import Strategy


class MonteCarloSimulator:
    """Run repeated‑game simulations and collect payoff distributions."""

    def __init__(
        self,
        game: NormalFormGame,
        p1_strategy: Strategy,
        p2_strategy: Strategy,
        *,
        rounds: int = 100,
    ):
        self.game = game
        self.p1_strategy = p1_strategy
        self.p2_strategy = p2_strategy
        self.rounds = rounds

    def run(self) -> Tuple[List[str], List[str], List[Tuple[float, float]]]:
        h1: List[str] = []
        h2: List[str] = []
        payoffs: List[Tuple[float, float]] = []
        for t in range(self.rounds):
            a1 = self.p1_strategy.first_move() if t == 0 else self.p1_strategy.next_move(h1, h2)
            a2 = self.p2_strategy.first_move() if t == 0 else self.p2_strategy.next_move(h2, h1)
            h1.append(a1)
            h2.append(a2)
            payoffs.append(self.game.payoff(a1, a2))
        return h1, h2, payoffs

    def summary(self) -> pd.Series:
        h1, h2, payoffs = self.run()
        p1, p2 = zip(*payoffs)
        # Handle single-round variance gracefully: ddof=1 yields nan; fall back to 0.0
        def _safe_var(values: List[float]) -> float:
            return float(np.var(values, ddof=1)) if len(values) > 1 else 0.0

        return pd.Series(
            {
                "p1_mean": np.mean(p1),
                "p2_mean": np.mean(p2),
                "p1_var": _safe_var(list(p1)),
                "p2_var": _safe_var(list(p2)),
                "p1_coop_rate": float(sum(m == "C" for m in h1)) / self.rounds,
                "p2_coop_rate": float(sum(m == "C" for m in h2)) / self.rounds,
            }
        )


def run_repeated_matchup(
    game: NormalFormGame,
    p1_strategy_factory: Callable[[], Strategy],
    p2_strategy_factory: Callable[[], Strategy],
    *,
    rounds: int = 100,
    repeats: int = 10,
    seed: int | None = None,
) -> pd.Series:
    """Run the same matchup multiple times and average the stats."""
    if repeats < 1:
        raise ValueError("repeats must be at least 1")
    summaries: List[pd.Series] = []
    base_seed = seed
    for i in range(repeats):
        if base_seed is not None:
            random.seed(base_seed + i)
        sim = MonteCarloSimulator(game, p1_strategy_factory(), p2_strategy_factory(), rounds=rounds)
        summaries.append(sim.summary())
    df = pd.DataFrame(summaries)
    averaged = df.mean(numeric_only=True)
    averaged["repeats"] = repeats
    return averaged
