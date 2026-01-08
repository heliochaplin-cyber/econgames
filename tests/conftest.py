"""Pytest configuration and shared fixtures."""

from __future__ import annotations

from typing import Generator

import pytest

from econgames import (
    AlwaysCooperate,
    AlwaysDefect,
    GrimTrigger,
    NormalFormGame,
    RandomStrategy,
    TitForTat,
)
from econgames.strategies import Strategy


@pytest.fixture
def prisoners_dilemma() -> NormalFormGame:
    """Provide a standard Prisoner's Dilemma game."""
    return NormalFormGame.prisoners_dilemma()


@pytest.fixture
def random_strategy() -> RandomStrategy:
    """Provide a RandomStrategy instance."""
    return RandomStrategy()


@pytest.fixture
def tit_for_tat() -> TitForTat:
    """Provide a TitForTat strategy instance."""
    return TitForTat()


@pytest.fixture
def grim_trigger() -> GrimTrigger:
    """Provide a GrimTrigger strategy instance."""
    return GrimTrigger()


@pytest.fixture(params=[RandomStrategy, TitForTat, GrimTrigger, AlwaysCooperate, AlwaysDefect])
def strategy_class(request: pytest.FixtureRequest) -> type[Strategy]:
    """Parametrized fixture providing all strategy classes."""
    return request.param  # type: ignore[no-any-return]


@pytest.fixture
def strategy_instance(strategy_class: type[Strategy]) -> Strategy:
    """Provide instances of all strategy types."""
    return strategy_class()
