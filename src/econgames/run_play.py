from __future__ import annotations

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from econgames.cli import app

if __name__ == "__main__":
    sys.argv = [
        "econgames", "play",
        "--strategy1", "random",
        "--strategy2", "random",
        "--rounds", "10",
    ]
    app()
