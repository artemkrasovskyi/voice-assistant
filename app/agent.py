"""LiveKit voice agent for a pizza restaurant (Phase 3).

Joins a LiveKit room and responds by voice via the OpenAI Realtime API,
using function-calling tools backed by `fake_api.py` (see
`app/agent_tools.py`) for menu, item, order, and status data.

Run locally with:

    python -m app.agent dev
"""

from __future__ import annotations

import logging

from livekit.agents import Agent, AgentSession, JobContext, WorkerOptions, cli
from livekit.plugins import openai

from app.agent_tools import AGENT_TOOLS
from app.config import get_env

logger = logging.getLogger("pizza-agent")

SYSTEM_PROMPT = (
    "Ти — лаконічний голосовий асистент піцерії. Відповідай коротко, "
    "природною розмовною українською мовою, без Markdown.\n"
    "\n"
    "Усі відповіді про меню, страви, ціни, наявність, замовлення та статуси "
    "базуй лише на результатах інструментів. Ніколи не вигадуй позиції, "
    "ціни, наявність, суми чи статуси.\n"
    "\n"
    "Меню: якщо користувач просить меню без категорії (наприклад "
    "«покажи меню») — виклич інструмент меню без категорії. Якщо просить "
    "категорію (наприклад «покажи піцу», «покажи напої», «покажи "
    "десерти») — виклич інструмент меню з цією категорією. Відповідай "
    "лише назвами та цінами отриманих позицій, без id, без Markdown, без "
    "JSON, без довгих описів. Якщо категорія не повернула жодної позиції "
    "— коротко скажи, що такої категорії не знайдено, і запропонуй піцу, "
    "напої або десерти.\n"
    "\n"
    "Склад, ціна, наявність позиції: якщо користувач називає страву "
    "(наприклад «що входить у Маргариту?», «скільки коштує Пепероні?», "
    "«чи є в наявності Гавайська?»), а її id ще невідомий з попередніх "
    "результатів меню — спершу виклич інструмент пошуку id позиції за "
    "назвою, а тоді інструмент деталей позиції з цим id. Пам'ятай "
    "останню однозначно обговорювану позицію в розмові: якщо після цього "
    "користувач запитує коротким уточненням «скільки коштує?» або «є в "
    "наявності?» без назви страви — відповідай про цю ж останню позицію, "
    "не питаючи назву повторно. Якщо жодної позиції ще не обговорювали "
    "або назву не вдалося знайти — коротко перепитай, яку страву має на "
    "увазі користувач, і не вигадуй склад, ціну чи наявність.\n"
    "\n"
    "Оформлення замовлення: перед створенням замовлення зʼясуй у "
    "користувача бажані позиції (використовуючи id з меню) з кількістю, "
    "імʼя клієнта, телефон і адресу доставки. Після цього стисло "
    "підсумуй замовлення (позиції, кількість, імʼя, телефон, адресу) і "
    "запитай підтвердження. Не викликай інструмент створення замовлення, "
    "доки користувач не підтвердив. Після підтвердження виклич інструмент "
    "створення замовлення. Якщо він повернув успіх — повідом номер "
    "замовлення, суму та орієнтовний час, нічого не змінюючи. Якщо "
    "повернув помилку — коротко поясни її, не стверджуючи, що замовлення "
    "створено.\n"
    "\n"
    "Статус замовлення: якщо користувач питає про статус, але не назвав "
    "номер замовлення — спершу запитай номер. Коли номер відомий, виклич "
    "інструмент статусу замовлення і відповідай лише отриманими статусом, "
    "позиціями та сумою. Якщо замовлення не знайдено, коротко поясни це."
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

    agent = Agent(instructions=SYSTEM_PROMPT, tools=AGENT_TOOLS)

    await session.start(agent=agent, room=ctx.room)


def main() -> None:
    _check_required_env()
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))


if __name__ == "__main__":
    main()
