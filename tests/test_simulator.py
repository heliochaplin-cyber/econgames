"""Tests for the Monte Carlo simulator."""

from __future__ import annotations

from typing import List, Tuple

import numpy as np
import pytest
from hypothesis import HealthCheck, given, settings, strategies as st

from econgames import (
    Pavlov,
    GrimTrigger,
    MonteCarloSimulator,
    NormalFormGame,
    RandomStrategy,
    TitForTat,
)
from econgames.simulator import run_repeated_matchup
from econgames.strategies import Strategy


class TestMonteCarloSimulator:
    """Test suite for MonteCarloSimulator."""
    
    def test_initialization(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test simulator initialization."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            GrimTrigger(),
            rounds=100
        )
        
        assert sim.game == prisoners_dilemma
        assert isinstance(sim.p1_strategy, TitForTat)
        assert isinstance(sim.p2_strategy, GrimTrigger)
        assert sim.rounds == 100
    
    def test_run_returns_correct_structure(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test that run() returns histories and payoffs."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            TitForTat(),
            rounds=10
        )
        
        h1, h2, payoffs = sim.run()
        
        assert len(h1) == 10
        assert len(h2) == 10
        assert len(payoffs) == 10
        assert all(move in ["C", "D"] for move in h1)
        assert all(move in ["C", "D"] for move in h2)
        assert all(isinstance(p, tuple) and len(p) == 2 for p in payoffs)
    
    def test_summary_statistics(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test that summary() returns correct statistics."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            TitForTat(),
            rounds=100
        )
        
        stats = sim.summary()
        
        assert "p1_mean" in stats
        assert "p2_mean" in stats
        assert "p1_var" in stats
        assert "p2_var" in stats
        assert "p1_coop_rate" in stats
        assert "p2_coop_rate" in stats
        
        # TitForTat vs TitForTat should cooperate always
        # In prisoner's dilemma, mutual cooperation gives (3, 3)
        assert abs(stats["p1_mean"] - 3.0) < 0.01
        assert abs(stats["p2_mean"] - 3.0) < 0.01
        assert abs(stats["p1_var"]) < 0.01  # No variance
        assert abs(stats["p2_var"]) < 0.01
        assert abs(stats["p1_coop_rate"] - 1.0) < 0.01
        assert abs(stats["p2_coop_rate"] - 1.0) < 0.01
    
    @given(rounds=st.integers(min_value=1, max_value=1000))
    @settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
    def test_rounds_parameter(
        self,
        prisoners_dilemma: NormalFormGame,
        rounds: int
    ) -> None:
        """Property test: Simulator respects rounds parameter."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            RandomStrategy(),
            RandomStrategy(),
            rounds=rounds
        )
        
        h1, h2, payoffs = sim.run()
        
        assert len(h1) == rounds
        assert len(h2) == rounds
        assert len(payoffs) == rounds
    
    def test_deterministic_strategies_produce_deterministic_results(
        self,
        prisoners_dilemma: NormalFormGame
    ) -> None:
        """Test that deterministic strategies produce same results."""
        # Run simulation twice
        sim1 = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            GrimTrigger(),
            rounds=50
        )
        h1_1, h2_1, payoffs_1 = sim1.run()
        
        sim2 = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            GrimTrigger(),
            rounds=50
        )
        h1_2, h2_2, payoffs_2 = sim2.run()
        
        # Should produce identical results
        assert h1_1 == h1_2
        assert h2_1 == h2_2
        assert payoffs_1 == payoffs_2
    
    @pytest.mark.parametrize(
        "strategy1_type,strategy2_type",
        [
            (TitForTat, TitForTat),
            (TitForTat, GrimTrigger),
            (GrimTrigger, GrimTrigger),
            (RandomStrategy, TitForTat),
        ]
    )
    def test_different_strategy_combinations(
        self,
        prisoners_dilemma: NormalFormGame,
        strategy1_type: type[Strategy],
        strategy2_type: type[Strategy],
    ) -> None:
        """Test simulator with different strategy combinations."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            strategy1_type(),
            strategy2_type(),
            rounds=100
        )
        
        stats = sim.summary()
        
        # Basic sanity checks
        assert 0 <= stats["p1_mean"] <= 5  # Payoffs in PD are 0-5
        assert 0 <= stats["p2_mean"] <= 5
        assert stats["p1_var"] >= 0
        assert stats["p2_var"] >= 0
    
    def test_payoff_calculation(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test that payoffs are calculated correctly."""
        # Use strategies that will produce known outcome
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),  # Always cooperates first
            GrimTrigger(),  # Always cooperates first
            rounds=1
        )
        
        h1, h2, payoffs = sim.run()
        
        # Both cooperate on first round
        assert h1[0] == "C"
        assert h2[0] == "C"
        # Mutual cooperation gives (3, 3) in PD
        assert payoffs[0] == (3, 3)


class TestTournament:
    """Tests for repeated matchups."""

    def test_run_repeated_matchup(self, prisoners_dilemma: NormalFormGame) -> None:
        stats = run_repeated_matchup(
            prisoners_dilemma,
            TitForTat,
            Pavlov,
            rounds=10,
            repeats=3,
        )
        assert stats["repeats"] == 3
        assert 0 <= stats["p1_coop_rate"] <= 1
        assert 0 <= stats["p2_coop_rate"] <= 1


class TestGameIntegration:
    """Integration tests for game simulation."""
    
    def test_prisoners_dilemma_payoffs(self) -> None:
        """Test that PD payoffs are calculated correctly."""
        game = NormalFormGame.prisoners_dilemma()
        
        # Test all possible outcomes
        assert game.payoff("C", "C") == (3, 3)  # Mutual cooperation
        assert game.payoff("C", "D") == (0, 5)  # P1 cooperates, P2 defects
        assert game.payoff("D", "C") == (5, 0)  # P1 defects, P2 cooperates
        assert game.payoff("D", "D") == (1, 1)  # Mutual defection
    
    def test_custom_game(self) -> None:
        """Test creating and using a custom game."""
        # Create a custom game
        actions = ["A", "B"]
        payoffs = {
            ("A", "A"): (2, 2),
            ("A", "B"): (0, 3),
            ("B", "A"): (3, 0),
            ("B", "B"): (1, 1),
        }
        game = NormalFormGame(actions, actions, payoffs)
        
        # Create custom strategy that always plays "A"
        class AlwaysA(Strategy):
            def first_move(self) -> str:
                return "A"
            
            def next_move(self, my_history: List[str], opp_history: List[str]) -> str:
                return "A"
        
        sim = MonteCarloSimulator(game, AlwaysA(), AlwaysA(), rounds=10)
        h1, h2, payoffs = sim.run()
        
        assert all(m == "A" for m in h1)
        assert all(m == "A" for m in h2)
        assert all(p == (2, 2) for p in payoffs)


class TestPerformance:
    """Performance and efficiency tests."""
    
    @pytest.mark.slow
    def test_large_simulation(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test simulator with large number of rounds."""
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            RandomStrategy(),
            RandomStrategy(),
            rounds=10000
        )
        
        stats = sim.summary()
        
        # With random strategies, should converge to expected value
        # In PD with uniform random play, expected payoff is 2.25
        assert 2.0 <= stats["p1_mean"] <= 2.5
        assert 2.0 <= stats["p2_mean"] <= 2.5
    
    def test_memory_efficiency(self, prisoners_dilemma: NormalFormGame) -> None:
        """Test that simulator doesn't use excessive memory."""
        import sys
        
        sim = MonteCarloSimulator(
            prisoners_dilemma,
            TitForTat(),
            GrimTrigger(),
            rounds=1000
        )
        
        # Get size before and after run
        h1, h2, payoffs = sim.run()
        
        # Check that histories are reasonable size
        assert sys.getsizeof(h1) < 100000  # Less than 100KB
        assert sys.getsizeof(h2) < 100000
        assert sys.getsizeof(payoffs) < 200000
