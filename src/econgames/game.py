from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Sequence, Tuple


@dataclass(slots=True)
class NormalFormGame:
    """A 2‑player normal‑form game with payoff matrix.

    Payoff matrices are given as dictionaries mapping (action_p1, action_p2)
    to a tuple (payoff_p1, payoff_p2).
    """

    actions_p1: Sequence[str]
    actions_p2: Sequence[str]
    payoff_matrix: Dict[Tuple[str, str], Tuple[float, float]]

    def payoff(self, action_p1: str, action_p2: str) -> Tuple[float, float]:
        return self.payoff_matrix[(action_p1, action_p2)]

    @classmethod
    def prisoners_dilemma(cls) -> "NormalFormGame":
        actions = ["C", "D"]  # Cooperate / Defect
        payoffs = {
            ("C", "C"): (3, 3),
            ("C", "D"): (0, 5),
            ("D", "C"): (5, 0),
            ("D", "D"): (1, 1),
        }
        return cls(actions, actions, payoffs)
