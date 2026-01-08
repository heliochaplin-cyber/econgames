"""Typer‑based command‑line interface for econgames."""

import json
import random
from pathlib import Path
from typing import List, Tuple

import typer

from .game import NormalFormGame
from .simulator import MonteCarloSimulator, run_repeated_matchup
from .strategies import (
    AlwaysCooperate,
    AlwaysDefect,
    GrimTrigger,
    Pavlov,
    RandomStrategy,
    Strategy,
    TitForTat,
)

app = typer.Typer(add_completion=False, help="Monte‑Carlo repeated‑game CLI.")

_STRATEGY_MAP = {
    "random": RandomStrategy,
    "tft": TitForTat,
    "grim": GrimTrigger,
    "coop": AlwaysCooperate,
    "defect": AlwaysDefect,
    "pavlov": Pavlov,
}


def _make_strategy(name: str) -> Strategy:
    try:
        return _STRATEGY_MAP[name]()
    except KeyError:
        # Emit friendly message to stdout so CLI tests can assert on it
        choices = list(_STRATEGY_MAP)
        typer.echo(f"Unknown strategy '{name}'. Choices: {choices}")
        raise typer.BadParameter(f"Unknown strategy '{name}'. Choices: {choices}")


@app.command()
def play(
    strategy1: str = "random",
    strategy2: str = "random",
    rounds: int = 100,
    seed: int | None = typer.Option(None, help="Optional random seed"),
) -> None:
    """Run a simulation of the repeated Prisoner's Dilemma."""
    if seed is not None:
        random.seed(seed)
    game = NormalFormGame.prisoners_dilemma()
    s1 = _make_strategy(strategy1)
    s2 = _make_strategy(strategy2)
    sim = MonteCarloSimulator(game, s1, s2, rounds=rounds)
    stats = sim.summary()
    typer.echo(json.dumps(stats.to_dict(), indent=2))


@app.command()
def tournament(
    rounds: int = 100,
    repeats: int = 10,
    strategies: List[str] = typer.Argument(None, help="Optional list of strategies to include"),
    export_csv: Path | None = typer.Option(None, help="Optional path to save results as CSV"),
    seed: int | None = typer.Option(None, help="Optional random seed for reproducibility"),
) -> None:
    """Run all pairings (with repeats) and average their stats."""
    if seed is not None:
        random.seed(seed)
    game = NormalFormGame.prisoners_dilemma()
    chosen: List[Tuple[str, type[Strategy]]]
    if strategies:
        chosen = []
        for name in strategies:
            chosen.append((name, _STRATEGY_MAP[name]))  # Will raise if invalid
    else:
        chosen = list(_STRATEGY_MAP.items())

    results = []
    for name1, cls1 in chosen:
        for name2, cls2 in chosen:
            stats = run_repeated_matchup(
                game,
                cls1,
                cls2,
                rounds=rounds,
                repeats=repeats,
                seed=seed,
            )
            row = {"strategy1": name1, "strategy2": name2, **stats.to_dict()}
            results.append(row)
    if export_csv:
        import pandas as pd

        df = pd.DataFrame(results)
        df.to_csv(export_csv, index=False)
        typer.echo(f"Saved CSV to {export_csv}")
    else:
        typer.echo(json.dumps(results, indent=2))


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    """Allow running the CLI without explicitly typing the subcommand."""
    if ctx.invoked_subcommand is None:
        ctx.invoke(play)


if __name__ == "__main__":  # pragma: no cover
    app()
