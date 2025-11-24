"""Typer‑based command‑line interface for econgames."""

import json

import typer

from .game import NormalFormGame
from .simulator import MonteCarloSimulator
from .strategies import GrimTrigger, RandomStrategy, Strategy, TitForTat

app = typer.Typer(add_completion=False, help="Monte‑Carlo repeated‑game CLI.")

_STRATEGY_MAP = {
    "random": RandomStrategy,
    "tft": TitForTat,
    "grim": GrimTrigger,
}


def _make_strategy(name: str) -> Strategy:
    try:
        return _STRATEGY_MAP[name]()
    except KeyError:
        raise typer.BadParameter(f"Unknown strategy '{name}'. Choices: {list(_STRATEGY_MAP)}")


@app.command()
def play(strategy1: str = "random", strategy2: str = "random", rounds: int = 100) -> None:
    """Run a simulation of the repeated Prisoner's Dilemma."""
    game = NormalFormGame.prisoners_dilemma()
    s1 = _make_strategy(strategy1)
    s2 = _make_strategy(strategy2)
    sim = MonteCarloSimulator(game, s1, s2, rounds=rounds)
    stats = sim.summary()
    typer.echo(json.dumps(stats.to_dict(), indent=2))


if __name__ == "__main__":  # pragma: no cover
    app()
