from __future__ import annotations

from typing import List, Tuple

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
        _, _, payoffs = self.run()
        p1, p2 = zip(*payoffs)
        return pd.Series(
            {
                "p1_mean": np.mean(p1),
                "p2_mean": np.mean(p2),
                "p1_var": np.var(p1, ddof=1),
                "p2_var": np.var(p2, ddof=1),
            }
        )
