"""Environment/configuration loading for the agent runtime.

Loads variables from a local `.env` file (see `.env.example`) so that
LiveKit/OpenAI credentials and settings are available via `os.environ`
without hardcoding them in source.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()


def get_env(name: str, default: str | None = None) -> str | None:
    """Read an environment variable, falling back to `default` if unset."""
    return os.environ.get(name, default)
