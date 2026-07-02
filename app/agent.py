"""Minimal LiveKit voice agent (Phase 1).

Joins a LiveKit room and responds by voice via the OpenAI Realtime API.
No tools are registered in this phase - see `app/tools.py` for the mock
API functions that will be wired in later.

Run locally with:

    python -m app.agent dev
"""

from __future__ import annotations

import logging

from livekit.agents import Agent, AgentSession, JobContext, WorkerOptions, cli
from livekit.plugins import openai

from app.config import get_env

logger = logging.getLogger("pizza-agent")

SYSTEM_PROMPT = (
    "Ти — лаконічний голосовий асистент піцерії. Відповідай коротко, "
    "природною розмовною українською мовою, без Markdown. Це початковий "
    "тестовий режим: меню, замовлення та інші інструменти ще не підключені, "
    "тож просто веди звичайну розмову та підтверджуй, що чуєш співрозмовника."
)

REQUIRED_ENV_VARS = (
    "LIVEKIT_URL",
    "LIVEKIT_API_KEY",
    "LIVEKIT_API_SECRET",
    "OPENAI_API_KEY",
)


def _check_required_env() -> None:
    missing = [name for name in REQUIRED_ENV_VARS if not get_env(name)]
    if missing:
        raise RuntimeError(
            "Missing required environment variable(s): "
            f"{', '.join(missing)}. Copy .env.example to .env and fill them in."
        )


async def entrypoint(ctx: JobContext) -> None:
    await ctx.connect()

    realtime_model = get_env("OPENAI_REALTIME_MODEL", "gpt-realtime-mini")

    session = AgentSession(
        llm=openai.realtime.RealtimeModel(model=realtime_model),
    )

    agent = Agent(instructions=SYSTEM_PROMPT)

    await session.start(agent=agent, room=ctx.room)


def main() -> None:
    _check_required_env()
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))


if __name__ == "__main__":
    main()
