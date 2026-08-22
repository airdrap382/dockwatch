"""DockWatch: Tails container logs across a compose project with filters and highlighted error lines."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]