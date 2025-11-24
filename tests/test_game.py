"""Tests for game definitions."""

from __future__ import annotations

from typing import Dict, Tuple

import pytest
from hypothesis import given, strategies as st

from econgames import NormalFormGame


class TestNormalFormGame:
    """Test suite for NormalFormGame."""
    
    def test_initialization(self) -> None:
        """Test game initialization."""
        actions = ["A", "B"]
        payoffs = {
            ("A", "A"): (1, 1),
            ("A", "B"): (0, 2),
            ("B", "A"): (2, 0),
            ("B", "B"): (1, 1),
        }
        
        game = NormalFormGame(actions, actions, payoffs)
        
        assert game.actions_p1 == ["A", "B"]
        assert game.actions_p2 == ["A", "B"]
        assert game.payoff_matrix == payoffs
    
    def test_payoff_retrieval(self) -> None:
        """Test retrieving payoffs."""
        actions = ["X", "Y"]
        payoffs = {
            ("X", "X"): (3, 3),
            ("X", "Y"): (1, 4),
            ("Y", "X"): (4, 1),
            ("Y", "Y"): (2, 2),
        }
        
        game = NormalFormGame(actions, actions, payoffs)
        
        assert game.payoff("X", "X") == (3, 3)
        assert game.payoff("X", "Y") == (1, 4)
        assert game.payoff("Y", "X") == (4, 1)
        assert game.payoff("Y", "Y") == (2, 2)
    
    def test_prisoners_dilemma_structure(self) -> None:
        """Test that prisoners_dilemma creates correct game."""
        game = NormalFormGame.prisoners_dilemma()
        
        assert game.actions_p1 == ["C", "D"]
        assert game.actions_p2 == ["C", "D"]
        
        # Verify PD payoff structure
        assert game.payoff("C", "C") == (3, 3)  # Reward
        assert game.payoff("C", "D") == (0, 5)  # Sucker, Temptation
        assert game.payoff("D", "C") == (5, 0)  # Temptation, Sucker
        assert game.payoff("D", "D") == (1, 1)  # Punishment
    
    def test_prisoners_dilemma_properties(self) -> None:
        """Test that PD satisfies game-theoretic properties."""
        game = NormalFormGame.prisoners_dilemma()
        
        cc = game.payoff("C", "C")[0]  # Reward
        cd = game.payoff("C", "D")[0]  # Sucker
        dc = game.payoff("D", "C")[0]  # Temptation
        dd = game.payoff("D", "D")[0]  # Punishment
        
        # PD inequalities: T > R > P > S
        assert dc > cc > dd > cd  # 5 > 3 > 1 > 0
        
        # Also: 2R > T + S (mutual cooperation better than alternating)
        assert 2 * cc > dc + cd  # 6 > 5
    
    def test_symmetric_game(self) -> None:
        """Test that PD is symmetric."""
        game = NormalFormGame.prisoners_dilemma()
        
        # Check symmetry: payoff(a, b)[0] == payoff(b, a)[1]
        for a1 in ["C", "D"]:
            for a2 in ["C", "D"]:
                p1_payoff = game.payoff(a1, a2)[0]
                p2_payoff = game.payoff(a2, a1)[1]
                assert p1_payoff == p2_payoff
    
    def test_invalid_action_raises_error(self) -> None:
        """Test that invalid actions raise KeyError."""
        game = NormalFormGame.prisoners_dilemma()
        
        with pytest.raises(KeyError):
            game.payoff("Invalid", "C")
        
        with pytest.raises(KeyError):
            game.payoff("C", "Invalid")
    
    @given(
        n_actions=st.integers(min_value=1, max_value=10),
        seed=st.integers(),
    )
    def test_random_game_creation(self, n_actions: int, seed: int) -> None:
        """Property test: Can create games with various sizes."""
        import random
        random.seed(seed)
        
        # Create random action names
        actions_p1 = [f"A{i}" for i in range(n_actions)]
        actions_p2 = [f"B{i}" for i in range(n_actions)]
        
        # Create random payoff matrix
        payoffs: Dict[Tuple[str, str], Tuple[float, float]] = {}
        for a1 in actions_p1:
            for a2 in actions_p2:
                p1 = random.uniform(0, 10)
                p2 = random.uniform(0, 10)
                payoffs[(a1, a2)] = (p1, p2)
        
        # Should be able to create game
        game = NormalFormGame(actions_p1, actions_p2, payoffs)
        
        # Verify all payoffs are accessible
        for a1 in actions_p1:
            for a2 in actions_p2:
                payoff = game.payoff(a1, a2)
                assert isinstance(payoff, tuple)
                assert len(payoff) == 2
                assert all(isinstance(p, (int, float)) for p in payoff)


class TestGameFactory:
    """Test game factory methods."""
    
    def test_multiple_pd_instances_are_equal(self) -> None:
        """Test that multiple PD instances have same structure."""
        game1 = NormalFormGame.prisoners_dilemma()
        game2 = NormalFormGame.prisoners_dilemma()
        
        assert game1.actions_p1 == game2.actions_p1
        assert game1.actions_p2 == game2.actions_p2
        assert game1.payoff_matrix == game2.payoff_matrix
    
    def test_can_extend_with_new_games(self) -> None:
        """Test that we can add new game types."""
        
        class ExtendedGame(NormalFormGame):
            @classmethod
            def stag_hunt(cls) -> "ExtendedGame":
                """Create a Stag Hunt game."""
                actions = ["Stag", "Hare"]
                payoffs = {
                    ("Stag", "Stag"): (3, 3),
                    ("Stag", "Hare"): (0, 2),
                    ("Hare", "Stag"): (2, 0),
                    ("Hare", "Hare"): (1, 1),
                }
                return cls(actions, actions, payoffs)
        
        game = ExtendedGame.stag_hunt()
        
        assert game.actions_p1 == ["Stag", "Hare"]
        assert game.payoff("Stag", "Stag") == (3, 3)
        assert game.payoff("Hare", "Hare") == (1, 1)