from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import List


class Strategy(ABC):
    """Base strategy for repeated play."""

    @abstractmethod
    def first_move(self) -> str:  # "C" or "D"
        ...

    @abstractmethod
    def next_move(self, my_history: List[str], opp_history: List[str]) -> str: ...


class RandomStrategy(Strategy):
    def first_move(self) -> str:
        return random.choice(["C", "D"])

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        return random.choice(["C", "D"])


class TitForTat(Strategy):
    def first_move(self) -> str:
        return "C"

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        return opp_history[-1] if opp_history else "C"


class GrimTrigger(Strategy):
    def __init__(self) -> None:
        self._betrayed = False

    def first_move(self) -> str:
        return "C"

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        if "D" in opp_history:
            self._betrayed = True
        return "D" if self._betrayed else "C"


class AlwaysCooperate(Strategy):
    """Always plays 'C'."""

    def first_move(self) -> str:
        return "C"

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        return "C"


class AlwaysDefect(Strategy):
    """Always plays 'D'."""

    def first_move(self) -> str:
        return "D"

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        return "D"


class Pavlov(Strategy):
    """Win-stay, lose-shift: repeat last move if it matched opponent's, else switch."""

    def first_move(self) -> str:
        return "C"

    def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
        if not my_history:
            return "C"
        last_my = my_history[-1]
        last_opp = opp_history[-1]
        # If we matched last time, stay; otherwise flip.
        return last_my if last_my == last_opp else ("D" if last_my == "C" else "C")
