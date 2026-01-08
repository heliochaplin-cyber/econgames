"""Tests for the CLI interface."""

from __future__ import annotations

import json
from typing import Any

import pytest
from typer.testing import CliRunner

from econgames.cli import app

runner = CliRunner()


class TestCLI:
    """Test suite for CLI interface."""
    
    def test_cli_runs(self) -> None:
        """Test that CLI runs without errors."""
        result = runner.invoke(app, ["play", "--rounds", "10"])
        assert result.exit_code == 0
    
    def test_cli_output_is_json(self) -> None:
        """Test that CLI outputs valid JSON."""
        result = runner.invoke(app, ["play", "--rounds", "10"])
        assert result.exit_code == 0
        
        # Should be valid JSON
        data = json.loads(result.stdout)
        assert isinstance(data, dict)
        assert "p1_mean" in data
        assert "p2_mean" in data
        assert "p1_var" in data
        assert "p2_var" in data
    
    @pytest.mark.parametrize(
        "strategy1,strategy2",
        [
            ("random", "random"),
            ("tft", "tft"),
            ("grim", "grim"),
            ("tft", "grim"),
            ("random", "tft"),
        ]
    )
    def test_cli_strategies(self, strategy1: str, strategy2: str) -> None:
        """Test CLI with different strategy combinations."""
        result = runner.invoke(
            app,
            ["play", "--strategy1", strategy1, "--strategy2", strategy2, "--rounds", "50"]
        )
        assert result.exit_code == 0
        
        data = json.loads(result.stdout)
        assert isinstance(data["p1_mean"], float)
        assert isinstance(data["p2_mean"], float)
    
    def test_cli_invalid_strategy(self) -> None:
        """Test CLI with invalid strategy name."""
        result = runner.invoke(
            app,
            ["play", "--strategy1", "invalid", "--rounds", "10"]
        )
        assert result.exit_code != 0
        assert "Unknown strategy" in result.stdout
    
    @pytest.mark.parametrize("rounds", [1, 10, 100, 1000])
    def test_cli_rounds_parameter(self, rounds: int) -> None:
        """Test CLI with different round counts."""
        result = runner.invoke(
            app,
            ["play", "--rounds", str(rounds)]
        )
        assert result.exit_code == 0
        
        data = json.loads(result.stdout)
        # Just verify we got results
        assert "p1_mean" in data
    
    def test_cli_help(self) -> None:
        """Test that help message works."""
        result = runner.invoke(app, ["--help"])
        assert result.exit_code == 0
        assert "Monte‑Carlo repeated‑game CLI" in result.stdout
    
    def test_play_command_help(self) -> None:
        """Test play command help."""
        result = runner.invoke(app, ["play", "--help"])
        assert result.exit_code == 0
        assert "Run a simulation" in result.stdout
        assert "--strategy1" in result.stdout
        assert "--strategy2" in result.stdout
        assert "--rounds" in result.stdout
    
    def test_cli_default_parameters(self) -> None:
        """Test CLI with default parameters."""
        result = runner.invoke(app, ["play"])
        assert result.exit_code == 0
        
        # Should use default strategies (random vs random) and rounds (100)
        data = json.loads(result.stdout)
        assert isinstance(data, dict)
        assert all(key in data for key in ["p1_mean", "p2_mean", "p1_var", "p2_var"])

    def test_tournament_runs(self) -> None:
        """Test tournament command runs and returns list of results."""
        result = runner.invoke(app, ["tournament", "--rounds", "5", "--repeats", "2"])
        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert isinstance(data, list)
        assert len(data) > 0
        sample = data[0]
        for key in ["strategy1", "strategy2", "p1_mean", "p2_mean"]:
            assert key in sample

    def test_tournament_export_csv(self, tmp_path: "Path") -> None:
        """Test tournament CSV export works."""
        outfile = tmp_path / "tour.csv"
        result = runner.invoke(
            app,
            ["tournament", "--rounds", "5", "--repeats", "2", "--export-csv", str(outfile)],
        )
        assert result.exit_code == 0
        assert outfile.exists()
        contents = outfile.read_text()
        assert "strategy1" in contents


class TestCLIIntegration:
    """Integration tests for CLI with actual game logic."""
    
    def test_tft_vs_tft_cooperates(self) -> None:
        """Test that TitForTat vs TitForTat cooperates."""
        result = runner.invoke(
            app,
            ["play", "--strategy1", "tft", "--strategy2", "tft", "--rounds", "100"]
        )
        assert result.exit_code == 0
        
        data = json.loads(result.stdout)
        # Mutual cooperation in PD gives payoff of 3
        assert abs(data["p1_mean"] - 3.0) < 0.01
        assert abs(data["p2_mean"] - 3.0) < 0.01
        # Should have no variance
        assert abs(data["p1_var"]) < 0.01
        assert abs(data["p2_var"]) < 0.01
    
    def test_output_format_consistency(self) -> None:
        """Test that output format is consistent across runs."""
        result1 = runner.invoke(
            app,
            ["play", "--strategy1", "tft", "--strategy2", "grim", "--rounds", "50"]
        )
        result2 = runner.invoke(
            app,
            ["play", "--strategy1", "tft", "--strategy2", "grim", "--rounds", "50"]
        )
        
        data1 = json.loads(result1.stdout)
        data2 = json.loads(result2.stdout)
        
        # Should have same keys
        assert set(data1.keys()) == set(data2.keys())
        
        # For deterministic strategies, should have same values
        assert data1 == data2
