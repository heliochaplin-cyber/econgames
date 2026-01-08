"""Comprehensive tests for strategy implementations."""

from __future__ import annotations

from typing import List

import pytest
from hypothesis import HealthCheck, assume, given, settings, strategies as st

from econgames import (
    AlwaysCooperate,
    AlwaysDefect,
    GrimTrigger,
    Pavlov,
    RandomStrategy,
    TitForTat,
)
from econgames.strategies import Strategy


class TestStrategyBase:
    """Base tests that all strategies must pass."""
    
    def test_first_move_returns_valid_action(self, strategy_instance: Strategy) -> None:
        """Test that first_move returns either 'C' or 'D'."""
        move = strategy_instance.first_move()
        assert move in ["C", "D"], f"Invalid move: {move}"
    
    def test_next_move_returns_valid_action(self, strategy_instance: Strategy) -> None:
        """Test that next_move returns valid action."""
        history = ["C", "D", "C"]
        opp_history = ["D", "D", "C"]
        move = strategy_instance.next_move(history, opp_history)
        assert move in ["C", "D"], f"Invalid move: {move}"
    
    @given(
        my_history=st.lists(st.sampled_from(["C", "D"]), min_size=0, max_size=100),
        opp_history=st.lists(st.sampled_from(["C", "D"]), min_size=0, max_size=100),
    )
    @settings(
        suppress_health_check=[
            HealthCheck.function_scoped_fixture,
            HealthCheck.too_slow,
        ]
    )
    def test_next_move_handles_any_history(
        self,
        strategy_instance: Strategy,
        my_history: List[str],
        opp_history: List[str],
    ) -> None:
        """Property test: next_move handles any valid history."""
        # Ensure histories have same length (game constraint)
        min_len = min(len(my_history), len(opp_history))
        my_history = my_history[:min_len]
        opp_history = opp_history[:min_len]
        
        move = strategy_instance.next_move(my_history, opp_history)
        assert move in ["C", "D"]


class TestRandomStrategy:
    """Tests specific to RandomStrategy."""
    
    def test_produces_both_moves(self) -> None:
        """Test that RandomStrategy produces both C and D over many iterations."""
        strategy = RandomStrategy()
        moves = [strategy.first_move() for _ in range(100)]
        
        assert "C" in moves, "RandomStrategy never cooperated"
        assert "D" in moves, "RandomStrategy never defected"
    
    @given(seed=st.integers())
    def test_deterministic_with_seed(self, seed: int) -> None:
        """Test that RandomStrategy is deterministic with fixed seed."""
        import random
        
        # First run
        random.seed(seed)
        s1 = RandomStrategy()
        moves1 = [s1.first_move() for _ in range(10)]
        
        # Second run with same seed
        random.seed(seed)
        s2 = RandomStrategy()
        moves2 = [s2.first_move() for _ in range(10)]
        
        # Should produce same sequence
        assert moves1 == moves2


class TestAlwaysCooperate:
    """Tests for AlwaysCooperate."""

    def test_always_c(self) -> None:
        strategy = AlwaysCooperate()
        assert strategy.first_move() == "C"
        assert strategy.next_move(["D", "D"], ["D", "C"]) == "C"


class TestAlwaysDefect:
    """Tests for AlwaysDefect."""

    def test_always_d(self) -> None:
        strategy = AlwaysDefect()
        assert strategy.first_move() == "D"
        assert strategy.next_move(["C", "C"], ["C", "D"]) == "D"


class TestPavlov:
    """Tests for Pavlov (win-stay, lose-shift)."""

    def test_first_move_c(self) -> None:
        assert Pavlov().first_move() == "C"

    @pytest.mark.parametrize(
        ("my_history", "opp_history", "expected"),
        [
            (["C"], ["C"], "C"),  # both matched, stay
            (["C"], ["D"], "D"),  # mismatch, switch
            (["D"], ["D"], "D"),  # matched defection, stay defect
            (["D"], ["C"], "C"),  # mismatch, switch back to cooperate
        ],
    )
    def test_win_stay_lose_shift(
        self,
        my_history: List[str],
        opp_history: List[str],
        expected: str,
    ) -> None:
        strategy = Pavlov()
        assert strategy.next_move(my_history, opp_history) == expected


class TestTitForTat:
    """Tests specific to TitForTat strategy."""
    
    def test_cooperates_first(self) -> None:
        """Test that TitForTat always cooperates first."""
        strategy = TitForTat()
        assert strategy.first_move() == "C"
    
    def test_copies_opponent_last_move(self) -> None:
        """Test that TitForTat copies opponent's last move."""
        strategy = TitForTat()
        
        # Opponent cooperated last
        assert strategy.next_move(["C"], ["C"]) == "C"
        
        # Opponent defected last
        assert strategy.next_move(["C"], ["D"]) == "D"
    
    def test_handles_empty_history(self) -> None:
        """Test TitForTat with empty history."""
        strategy = TitForTat()
        # Should cooperate when no history
        assert strategy.next_move([], []) == "C"
    
    @given(
        history_length=st.integers(min_value=1, max_value=100),
        last_move=st.sampled_from(["C", "D"]),
    )
    def test_always_copies_last(self, history_length: int, last_move: str) -> None:
        """Property test: TitForTat always copies opponent's last move."""
        strategy = TitForTat()
        
        # Build history with random moves except last
        my_history = ["C"] * history_length
        opp_history = ["C"] * (history_length - 1) + [last_move]
        
        assert strategy.next_move(my_history, opp_history) == last_move


class TestGrimTrigger:
    """Tests specific to GrimTrigger strategy."""
    
    def test_cooperates_initially(self) -> None:
        """Test that GrimTrigger cooperates initially."""
        strategy = GrimTrigger()
        assert strategy.first_move() == "C"
    
    def test_cooperates_until_betrayal(self) -> None:
        """Test that GrimTrigger cooperates until opponent defects."""
        strategy = GrimTrigger()
        
        # No defection yet
        assert strategy.next_move(["C", "C"], ["C", "C"]) == "C"
    
    def test_defects_after_betrayal(self) -> None:
        """Test that GrimTrigger defects forever after betrayal."""
        strategy = GrimTrigger()
        
        # First betrayal
        assert strategy.next_move(["C"], ["D"]) == "D"
        
        # Even if opponent cooperates again
        assert strategy.next_move(["C", "D"], ["D", "C"]) == "D"
        assert strategy.next_move(["C", "D", "D"], ["D", "C", "C"]) == "D"
    
    def test_remembers_betrayal_across_calls(self) -> None:
        """Test that GrimTrigger maintains state across calls."""
        strategy = GrimTrigger()
        
        # Trigger betrayal
        strategy.next_move(["C"], ["D"])
        
        # Should still remember in next call
        assert strategy.next_move(["C", "D"], ["D", "C"]) == "D"
    
    @given(
        pre_betrayal=st.integers(min_value=0, max_value=50),
        post_betrayal=st.integers(min_value=0, max_value=50),
    )
    def test_betrayal_is_permanent(self, pre_betrayal: int, post_betrayal: int) -> None:
        """Property test: Once betrayed, GrimTrigger always defects."""
        assume(post_betrayal > 0)  # Need at least one move after betrayal
        
        strategy = GrimTrigger()
        
        # Build history with cooperation then betrayal
        my_history = ["C"] * (pre_betrayal + post_betrayal + 1)
        opp_history = ["C"] * pre_betrayal + ["D"] + ["C"] * post_betrayal
        
        # Should defect after betrayal
        assert strategy.next_move(my_history, opp_history) == "D"


class TestStrategyInteractions:
    """Test interactions between different strategies."""
    
    @pytest.mark.parametrize(
        "strategy1,strategy2,expected_pattern",
        [
            (TitForTat, TitForTat, "always_cooperate"),
            (GrimTrigger, TitForTat, "always_cooperate"),
        ],
    )
    def test_cooperation_patterns(
        self,
        strategy1: type[Strategy],
        strategy2: type[Strategy],
        expected_pattern: str,
    ) -> None:
        """Test known cooperation patterns between strategies."""
        s1 = strategy1()
        s2 = strategy2()
        
        history1: List[str] = []
        history2: List[str] = []
        
        for _ in range(10):
            if not history1:
                move1 = s1.first_move()
                move2 = s2.first_move()
            else:
                move1 = s1.next_move(history1, history2)
                move2 = s2.next_move(history2, history1)
            
            history1.append(move1)
            history2.append(move2)
        
        if expected_pattern == "always_cooperate":
            assert all(m == "C" for m in history1)
            assert all(m == "C" for m in history2)
