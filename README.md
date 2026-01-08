# 🎮 EconGames: Monte-Carlo Game Theory Toolkit

> 📚 **This is a GitHub Template Repository** - Click "Use this template" button above to create your own project based on this scaffold!
> 
> 📋 **Full Project Specification**: See [PROJECT_SPECIFICATION.md](PROJECT_SPECIFICATION.md) for detailed requirements and milestones

[![CI](https://github.com/yourusername/econgames/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/econgames/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/yourusername/econgames/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/econgames)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![MyPy](https://img.shields.io/badge/type_checker-mypy-blue)](http://mypy-lang.org/)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)

A **template repository** for building a Monte-Carlo simulator for repeated normal-form games, with strict software engineering practices enforced.

## 📋 Project Requirements

This project demonstrates professional Python development practices:

- **Type Safety**: Strict MyPy type checking with zero tolerance for type errors
- **Code Quality**: Enforced with Ruff (includes formatting and import sorting)
- **Testing**: Minimum 80% code coverage with pytest
- **Documentation**: Google-style docstrings required for all public APIs
- **Security**: Automated vulnerability scanning with Bandit and pip-audit
- **CI/CD**: Comprehensive GitHub Actions pipeline testing on multiple OS and Python versions

## 🚀 Quick Start

### Using This Template

1. Click the **"Use this template"** button at the top of this repository
2. Create a new repository from this template
3. Clone your new repository locally

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager (recommended)
- Git

### Installation

```bash
# After creating your repository from this template:
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME

# Option A: Conda (recommended for reproducibility)
conda env create -f environment.yml
conda activate econgames

# Option B: Plain Python/uv
pip install uv
uv sync --extra dev
uv run pre-commit install
```

### Basic Usage

```bash
# Run a simulation via CLI
econgames play --strategy1 tft --strategy2 grim --rounds 200
# Reproducible run (seed the RNG)
econgames play --strategy1 random --strategy2 random --rounds 50 --seed 42

# Run a small tournament of all built‑in strategies (averaged over repeats)
econgames tournament --rounds 50 --repeats 5
# Save tournament results to CSV
econgames tournament --rounds 50 --repeats 5 --export-csv results.csv
# Generate heatmaps (requires matplotlib)
python scripts/make_heatmaps.py

# Or use as a library
from econgames import MonteCarloSimulator, NormalFormGame, TitForTat, GrimTrigger

game = NormalFormGame.prisoners_dilemma()
sim = MonteCarloSimulator(game, TitForTat(), GrimTrigger(), rounds=1000)
stats = sim.summary()
print(stats)

# Run a repeated matchup many times and average the stats
from econgames.simulator import run_repeated_matchup
from econgames import Pavlov, AlwaysCooperate

avg_stats = run_repeated_matchup(game, Pavlov, AlwaysCooperate, rounds=200, repeats=10)
print(avg_stats)
```

### Repository Structure (required checklist)
```
econgames/
├── README.md              # Setup, usage, expected output
├── PROPOSAL.md            # Project proposal (placeholder)
├── environment.yml        # Conda dependencies
├── requirements.txt       # Pip dependencies
├── main.py                # Entry point (python main.py)
├── src/                   # Source code
├── tests/                 # Tests (pytest)
├── data/                  # Data (currently none; see data/README.md)
├── results/               # Outputs (e.g., results/results.csv)
└── notebooks/             # Optional exploration
```

### Expected Output (example)

```json
{
  "p1_mean": 2.1,
  "p2_mean": 2.3,
  "p1_var": 4.7,
  "p2_var": 4.4,
  "p1_coop_rate": 0.5,
  "p2_coop_rate": 0.6
}
```

## 🛠️ Development Workflow

### Essential Make Commands

```bash
make help          # Show all available commands
make check         # Run ALL quality checks (lint, format, type, test, security, docs)
make fix           # Auto-fix code issues (format, lint fixes)
make test          # Run tests with coverage
make ci            # Simulate full CI pipeline locally
```

### Pre-commit Hooks

This project uses pre-commit hooks to ensure code quality. They run automatically on `git commit`:

```bash
# Install hooks (done automatically with make install-dev)
pre-commit install

# Run hooks manually
make pre-commit

# Update hooks to latest versions
make pre-commit-update
```

### Code Quality Standards

#### 1. Type Checking (REQUIRED)
All code must pass strict MyPy checks:

```python
# BAD - Missing type hints
def calculate_payoff(strategy, rounds):
    return sum(strategy.play(r) for r in range(rounds))

# GOOD - Fully typed
def calculate_payoff(strategy: Strategy, rounds: int) -> float:
    return sum(strategy.play(r) for r in range(rounds))
```

Run type checking:
```bash
make type-check
```

#### 2. Code Formatting (ENFORCED)
Code is automatically formatted with Black and isort:

```bash
make format        # Auto-format all code
make format-check  # Check if formatting is needed
```

#### 3. Linting (STRICT)
We use Ruff with extensive rule sets:

```bash
make lint          # Run linting checks
make lint-fix      # Auto-fix linting issues
```

Common issues and fixes:
- Unused imports → Remove them
- Missing docstrings → Add Google-style docstrings
- Complex functions → Refactor for simplicity

#### 4. Testing (80% COVERAGE MINIMUM)

```bash
make test          # Run tests with coverage report
make test-fast     # Quick test run without coverage
make test-watch    # Auto-run tests on file changes
```

Write comprehensive tests:

```python
import pytest
from hypothesis import given, strategies as st

from econgames import Strategy

class TestStrategy:
    """Test suite for Strategy implementations."""
    
    @given(rounds=st.integers(min_value=1, max_value=1000))
    def test_strategy_consistency(self, rounds: int) -> None:
        """Test that strategies produce consistent results."""
        # Your test here
        pass
    
    @pytest.mark.parametrize("strategy_type", ["tft", "grim", "random"])
    def test_strategy_types(self, strategy_type: str) -> None:
        """Test different strategy types."""
        # Your test here
        pass
```

#### 5. Documentation (REQUIRED)

All public functions/classes need Google-style docstrings:

```python
def simulate_game(
    strategy1: Strategy,
    strategy2: Strategy,
    rounds: int = 100,
) -> SimulationResult:
    """Simulate a repeated game between two strategies.
    
    Args:
        strategy1: First player's strategy.
        strategy2: Second player's strategy.
        rounds: Number of rounds to simulate. Defaults to 100.
    
    Returns:
        SimulationResult containing game statistics.
    
    Raises:
        ValueError: If rounds is less than 1.
    
    Examples:
        >>> result = simulate_game(TitForTat(), GrimTrigger())
        >>> print(result.average_payoff)
        2.5
    """
    if rounds < 1:
        raise ValueError("Rounds must be at least 1")
    # Implementation here
```

Check documentation:
```bash
make docs
```

### Security Scanning

```bash
make security      # Run all security checks
```

This includes:
- Bandit for security vulnerabilities
- Safety for known CVEs in dependencies  
- pip-audit for supply chain security

## 📁 Project Structure

```
econgames/
├── src/
│   └── econgames/
│       ├── __init__.py       # Package exports
│       ├── py.typed          # PEP 561 type marker
│       ├── cli.py           # CLI with Typer
│       ├── game.py          # Game definitions
│       ├── simulator.py     # Monte-Carlo engine
│       └── strategies.py    # Strategy implementations
├── tests/
│   ├── conftest.py          # Pytest fixtures
│   ├── test_game.py         # Game tests
│   ├── test_simulator.py   # Simulator tests
│   └── test_strategies.py  # Strategy tests
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI/CD
├── pyproject.toml           # Project configuration
├── Makefile                 # Development commands
├── .pre-commit-config.yaml  # Pre-commit hooks
└── README.md               # This file
```

## 🧪 Testing Strategy

### Unit Tests
- Test individual strategies in isolation
- Verify game mechanics
- Check edge cases

### Integration Tests
- Test strategy interactions
- Verify simulation consistency
- Check CLI functionality

### Property-Based Tests
Use Hypothesis for exhaustive testing:

```python
from hypothesis import given, strategies as st

@given(
    rounds=st.integers(min_value=1, max_value=10000),
    seed=st.integers()
)
def test_simulation_deterministic(rounds: int, seed: int) -> None:
    """Test that simulations are deterministic with same seed."""
    # Test implementation
```

## 🚢 CI/CD Pipeline

The project uses GitHub Actions for continuous integration:

1. **Lint & Format**: Check code style and formatting
2. **Type Check**: Verify type safety with MyPy
3. **Security**: Scan for vulnerabilities
4. **Tests**: Run on Python 3.10-3.12 across Linux, macOS, Windows
5. **Coverage**: Ensure >80% code coverage
6. **Documentation**: Verify docstring coverage and style
7. **Build**: Create distribution packages

## 📈 Performance Considerations

- Use NumPy for numerical computations
- Implement caching for expensive operations
- Profile with `cProfile` for bottlenecks
- Consider `numba` JIT compilation for hot paths

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run quality checks (`make check`)
5. Commit with conventional commits (`feat:`, `fix:`, `docs:`, etc.)
6. Push and create a Pull Request

### Commit Message Convention

```
feat: add new strategy implementation
fix: correct payoff calculation
docs: update API documentation
test: add integration tests
refactor: simplify simulator logic
perf: optimize matrix operations
style: format code with black
chore: update dependencies
```

## 📚 Advanced Topics

### Creating New Strategies

Implement the `Strategy` abstract base class:

```python
from typing import List
from econgames.strategies import Strategy

class MyStrategy(Strategy):
    """Custom strategy implementation."""
    
    def first_move(self) -> str:
        """Return first move (C or D)."""
        return "C"
    
    def next_move(
        self,
        my_history: List[str],
        opp_history: List[str]
    ) -> str:
        """Calculate next move based on history."""
        # Your logic here
        return "C" if len(opp_history) % 2 == 0 else "D"
```

### Extending the Game Framework

Add new game types by extending `NormalFormGame`:

```python
from econgames.game import NormalFormGame
import numpy as np

class CustomGame(NormalFormGame):
    """Custom game implementation."""
    
    @classmethod
    def my_game(cls) -> "CustomGame":
        """Create a custom game matrix."""
        payoff_matrix = np.array([
            [(3, 3), (0, 5)],
            [(5, 0), (1, 1)]
        ])
        return cls(payoff_matrix, ["Action1", "Action2"])
```

## 🐛 Debugging Tips

1. **Type Errors**: Run `mypy src/ --show-error-codes` for detailed type errors
2. **Test Failures**: Use `pytest -vvs` for verbose output
3. **Coverage Gaps**: Check `htmlcov/index.html` after running tests
4. **Performance**: Profile with `python -m cProfile -s cumulative`

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built as a teaching project for Advanced Programming 2025
- Inspired by Axelrod's tournaments and game theory research
- Uses modern Python tooling and best practices

## ⚠️ Important Notes for Students

1. **ALL** code must pass the quality checks - no exceptions
2. Type hints are **mandatory** - MyPy runs in strict mode
3. Tests must achieve **80% coverage minimum**
4. Documentation is **required** for all public APIs
5. Pre-commit hooks **must** be installed and passing
6. Security scanning will **fail** the build for critical issues

## 🔧 Troubleshooting

### Common Issues

**Issue**: Pre-commit hooks failing
```bash
# Fix formatting issues
make fix

# If hooks are outdated
make pre-commit-update
```

**Issue**: Type checking errors
```bash
# See detailed errors
uv run mypy src/ --show-error-codes --pretty

# Common fix: Add type hints
from typing import Optional, List, Dict
```

**Issue**: Low test coverage
```bash
# See what's not covered
make test
# Open htmlcov/index.html in browser

# Write tests for uncovered code
```

**Issue**: Import errors
```bash
# Ensure you're in virtual environment
source .venv/bin/activate  # On Unix
.venv\Scripts\activate     # On Windows

# Reinstall in editable mode
uv pip install -e .
```

## 📞 Support

For questions or issues:
1. Check existing [GitHub Issues](https://github.com/yourusername/econgames/issues)
2. Read the error messages carefully - they often contain the solution
3. Run `make check` to identify which quality check is failing
4. Consult the course materials and documentation

---

**Remember**: Good software engineering is not optional - it's a requirement! 🚀
