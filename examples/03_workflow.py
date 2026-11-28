r"""Этап 3. Банда агентов (Workflow) в Microsoft Agent Framework.

Несколько агентов с ролями, которых оркеструет Workflow.
Здесь — последовательная «банда»: developer пишет -> reviewer проверяет.
Каждый агент — отдельный Agent со своими инструкциями и клиентом.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\03_workflow.py
"""

import asyncio
import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient
from agent_framework.orchestrations import SequentialBuilder
from dotenv import load_dotenv

load_dotenv(override=True)


def make_client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )


async def main() -> None:
    # 1. Два агента с разными ролями.
    developer = Agent(
        name="developer",
        client=make_client(),
        instructions="Ты разработчик. Пиши короткий чистый код по задаче.",
    )
    reviewer = Agent(
        name="reviewer",
        client=make_client(),
        instructions="Ты ревьюер. Кратко оцени код: что хорошо, что поправить.",
    )

    # 2. Workflow: developer -> reviewer (последовательно).
    workflow = SequentialBuilder(
        name="dev-review",
        participants=[developer, reviewer],
    ).build()

    # 3. Запускаем «банду» на задаче.
    result = await workflow.run("Напиши функцию приветствия на Python (2 строки).")

    # get_outputs() — финальные ответы (последний агент, reviewer).
    for output in result.get_outputs():
        print(output)


if __name__ == "__main__":
    asyncio.run(main())