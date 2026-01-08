"""Public re‑exports for the econgames package."""

from .game import NormalFormGame  # noqa: F401
from .simulator import MonteCarloSimulator, run_repeated_matchup  # noqa: F401
from .strategies import (  # noqa: F401
    AlwaysCooperate,
    AlwaysDefect,
    GrimTrigger,
    Pavlov,
    RandomStrategy,
    TitForTat,
)

__all__ = [
    "NormalFormGame",
    "RandomStrategy",
    "TitForTat",
    "GrimTrigger",
    "AlwaysCooperate",
    "AlwaysDefect",
    "Pavlov",
    "MonteCarloSimulator",
    "run_repeated_matchup",
]
