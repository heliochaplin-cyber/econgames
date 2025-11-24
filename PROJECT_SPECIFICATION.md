# ECONGAMES: Monte-Carlo Game Theory Toolkit
## Project Specification for Individual Project

---

## Project Overview

In this project, you will develop ECONGAMES, a Python package that simulates repeated game-theoretic interactions using Monte Carlo methods. Game theory provides the mathematical framework for understanding strategic decision-making, from market competition to climate negotiations. Your task is to build a professional-grade simulation toolkit that researchers and students can use to explore these dynamics computationally.

The core challenge lies in implementing a flexible architecture that can handle various game types and strategies while maintaining rigorous software engineering standards. You will create a system where different strategies can compete in repeated games, collecting statistical data about their performance over thousands of iterations. This is not just a coding exercise—it's an opportunity to explore fundamental questions about cooperation, competition, and the emergence of social behavior through computational experiments.

## Problem Statement

Consider the classic Prisoner's Dilemma: two suspects are arrested and held in separate cells. Each must decide whether to cooperate with their partner (remain silent) or defect (testify against the other). The payoffs create a paradox—mutual cooperation yields good outcomes for both, but individual incentives push toward defection. When this game is repeated, fascinating dynamics emerge. Strategies like Tit-for-Tat (cooperate first, then copy the opponent's last move) can establish cooperation through reciprocity, while Grim Trigger strategies enforce cooperation through the threat of permanent retaliation.

Your ECONGAMES package must capture these dynamics programmatically. You need to design a system where:
- Games are defined by their payoff matrices
- Strategies are modular components that can be mixed and matched
- Simulations run efficiently for thousands of rounds
- Statistical analysis reveals which strategies perform best under different conditions

This is the same challenge faced by Robert Axelrod in his famous tournaments of the 1980s, which revolutionized our understanding of cooperation. Your implementation will allow users to reproduce his results and explore new questions.

## Technical Requirements

### Core Architecture

The package must be built around three fundamental abstractions: games, strategies, and simulations.

Your `NormalFormGame` class should represent any two-player game through its payoff matrix. While you must implement the Prisoner's Dilemma as a class method, the architecture should support any game that can be expressed in normal form. Think about games like Stag Hunt (coordination problems), Chicken (brinkmanship), or Battle of the Sexes (coordination with conflict). The payoff structure should be intuitive to define and efficient to query during simulations.

The `Strategy` abstract base class defines the interface that all strategies must implement. Each strategy needs two methods: `first_move()` for the opening move and `next_move(my_history, opponent_history)` for subsequent decisions. This simple interface enables complex behaviors. Your required implementations include:
- `RandomStrategy`: Chooses cooperate or defect with equal probability
- `TitForTat`: Cooperates first, then mirrors the opponent's last action
- `GrimTrigger`: Cooperates until the opponent defects once, then defects forever
- `AlwaysCooperate` and `AlwaysDefect`: Baseline strategies for comparison

Beyond these, consider implementing Pavlov (win-stay, lose-shift), Tit-for-Two-Tats (more forgiving), or strategies that analyze patterns in opponent behavior. Each strategy should be a self-contained class that maintains any necessary state between rounds.

The `MonteCarloSimulator` orchestrates the interactions. It must efficiently run thousands of game rounds, collecting data on moves and payoffs. The simulator should support both single runs and repeated experiments for statistical analysis. Think carefully about memory efficiency—storing every move of a million-round simulation could be problematic.

### Statistical Analysis

Raw simulation data is just the beginning. Your package must provide statistical tools to understand the results.

At minimum, implement calculation of means and variances for player payoffs. But meaningful analysis requires more: implement hypothesis testing to determine if one strategy significantly outperforms another. Consider metrics like cooperation rate, retaliation speed, and forgiveness index. The famous result that Tit-for-Tat wins not by beating opponents but by eliciting cooperation should be discoverable through your analysis tools.

For repeated experiments (running the same matchup multiple times with different random seeds), provide confidence intervals and test for convergence. Some strategy matchups may have deterministic outcomes, while others involving randomness will show statistical distributions.

### Command-Line Interface

The CLI should make common operations simple while allowing power users full control. Basic usage might look like:

```bash
econgames play --strategy1 tft --strategy2 grim --rounds 1000
```

This should output a clear JSON summary of results. But also support more complex operations:

```bash
econgames tournament --all-strategies --repeats 100 --rounds 10000 --export results.csv
econgames analyze results.csv --plot cooperation-rate
```

The interface should be self-documenting through `--help` flags and provide helpful error messages when given invalid inputs.

### Software Engineering Standards

This project enforces professional development practices without exception.

**Type Safety**: Every function must have complete type hints. Use generics, protocols, and type aliases where appropriate. MyPy must run in strict mode with zero errors. This isn't bureaucracy—type hints serve as executable documentation and catch entire classes of bugs.

**Testing**: Achieve 90% code coverage through a combination of unit tests, integration tests, and property-based tests. Use Hypothesis to generate random test cases—for instance, verify that payoffs are zero-sum in appropriate games or that strategies maintain consistent behavior. Test edge cases: what happens with zero rounds? With malformed payoff matrices? When strategies raise exceptions?

**Code Quality**: Configure Ruff with extensive rule sets covering style, complexity, and common errors. Use Black for consistent formatting. Document every public function with Google-style docstrings that explain not just what but why. Your code should be readable by someone unfamiliar with game theory.

**Continuous Integration**: Set up GitHub Actions to run all checks on every push. Tests must pass on Python 3.10, 3.11, and 3.12 across Linux, macOS, and Windows. Failed CI blocks merging—no exceptions.

## Extensions and Enhancements

Once the core system works, numerous extensions become possible. These are not required but demonstrate mastery:

**Evolutionary Dynamics**: Instead of fixed strategies, implement a population that evolves over time. Start with multiple copies of each strategy and let successful ones reproduce. This models how strategies might emerge in real populations through natural selection or cultural evolution.

**Network Games**: Extend beyond pairwise interactions to games on networks. Players only interact with neighbors on a graph, allowing you to study how network topology affects cooperation. Does clustering promote cooperation? Do scale-free networks favor different strategies than regular lattices?

**Machine Learning Strategies**: Implement strategies that learn opponent patterns using simple ML techniques. A strategy might use logistic regression to predict opponent moves or reinforcement learning to discover optimal responses.

**Visualization**: Create compelling visualizations of simulation results. Animate the evolution of cooperation over time. Show heat maps of payoffs across parameter ranges. Generate phase diagrams showing which strategies dominate under different game parameters.

**Performance Optimization**: For large-scale simulations, optimize performance through NumPy vectorization, Numba JIT compilation, or multiprocessing. Can you simulate a million rounds in under a second?

**Web Interface**: Build a Streamlit or Gradio app that lets users configure and run simulations interactively. Include real-time plotting of results and the ability to save and share configurations.

## Deliverables

Your final submission must include:

1. **A tagged GitHub repository** (v1.0.0) with all code, tests, and documentation. The repository should tell a story through its commit history—show your development process, not just the final result.

2. **A comprehensive README** that serves as both user guide and technical documentation. Someone should be able to understand what your package does, install it, and use it effectively just from reading this file.

3. **Published package on TestPyPI** that can be installed with pip. This demonstrates you understand the full lifecycle of Python package development.

4. **A technical report** (3-4 pages) that goes beyond describing what you built to explain the insights gained. What strategies performed best? Were there surprising results? How did your implementation choices affect performance?

5. **A live demonstration** where you'll run your simulator, explain your design decisions, and answer questions about game theory and your implementation.

## Academic Integrity

While you may research game theory concepts and look at existing implementations for inspiration, all code must be your own. If you reference academic papers or adapt algorithms from textbooks, cite them properly. Log any use of AI assistants in AI_LOG.md, noting what help was requested and how it was used.

The goal is not just to create working code but to demonstrate understanding. Be prepared to explain every design decision and implementation detail during your presentation.

## Getting Started

Begin by using the template repository to create your own project. The template includes all necessary configuration for testing, linting, and CI/CD—don't fight the tooling, embrace it. Start with the simplest possible implementation: two strategies playing one round of Prisoner's Dilemma. Get this working with tests, then gradually add features. Remember that a simple, well-tested implementation is better than a complex, buggy one.

Focus first on correctness, then on completeness, and finally on performance. Game theory has subtle edge cases—make sure your implementation handles them correctly before optimizing for speed.

---

## Summary

ECONGAMES challenges you to combine theoretical understanding with practical programming skills. You're not just implementing algorithms but building a research tool that could genuinely contribute to understanding cooperation and competition. The project demands professional software engineering practices because that's what distinguishes academic prototypes from useful tools.

Success requires balancing multiple concerns: clean architecture that's extensible, comprehensive testing that ensures correctness, clear documentation that enables others to use your work, and insightful analysis that demonstrates understanding. This is what real software development looks like—embrace the challenge and build something you're proud to put your name on.

---

## Resources & Support

### Essential Reading
- 📖 **Axelrod, R.** (1984) *The Evolution of Cooperation* - The classic work that started it all
- 📖 **Nowak, M.** (2006) *Evolutionary Dynamics* - Modern mathematical treatment
- 📖 [Game Theory .net](http://gametheory.net/) - Interactive tutorials and examples

### Python Libraries for Reference
- 🔧 [Axelrod](https://github.com/Axelrod-Python/Axelrod) - Existing implementation (cite if you reference!)
- 🔧 [Nashpy](https://github.com/drvinceknight/Nashpy) - Nash equilibrium computation
- 🔧 [Mesa](https://github.com/projectmesa/mesa) - Agent-based modeling framework

### Development Tools
- 🛠️ [MyPy Playground](https://mypy-play.net/) - Test type hints online
- 🛠️ [Regex101](https://regex101.com/) - Test regex patterns
- 🛠️ [Hypothesis](https://hypothesis.readthedocs.io/) - Property-based testing documentation
- 🛠️ [Sphinx](https://www.sphinx-doc.org/) - Documentation generator

### Getting Help
- 💬 **Office Hours**: Check course website for current schedule
- 💬 **GitHub Issues**: Use your repository's issue tracker for technical problems
- 💬 **Course Forums**: Post conceptual questions in the discussion board

---

*Questions? Contact course instructors during office hours or via email*