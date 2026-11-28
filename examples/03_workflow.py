r"""Этап 3. Банда агентов (Workflow) в Microsoft Agent Framework.

Несколько агентов с ролями, которых оркеструет Workflow.
Здесь — последовательная «банда» из трёх агентов:
    developer (пишет код) -> reviewer (ревью) -> tester (тесты).

В конце печатаем вклад КАЖДОГО агента, чтобы видеть всю цепочку.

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
    # 1. Три агента с разными ролями.
    developer = Agent(
        name="developer",
        client=make_client(),
        instructions="Ты разработчик. Пиши короткий чистый код по задаче.",
    )
    reviewer = Agent(
        name="reviewer",
        client=make_client(),
        instructions=(
            "Ты ревьюер. Тебе дают код, который написал developer. "
            "Твоя задача — ОЦЕНИТЬ этот код, а не писать свой. "
            "Категорически НЕ пиши и НЕ переписывай код. "
            "Ответ строго в формате:\n"
            "✅ Хорошо: <что нравится>\n"
            "⚠️ Поправить: <что улучшить>\n"
            "Если замечаний нет — напиши «Код хороший, замечаний нет»."
        ),
    )
    tester = Agent(
        name="tester",
        client=make_client(),
        instructions="Ты тестировщик. Кратко предложи, какие тесты нужны и что проверить.",
    )

    # 2. Workflow: developer -> reviewer -> tester (последовательно).
    workflow = SequentialBuilder(
        name="dev-review-test",
        participants=[developer, reviewer, tester],
        chain_only_agent_responses=True,
    ).build()

    # 3. Запускаем «банду» на задаче.
    result = await workflow.run("Напиши функцию сложения двух чисел на Python (2 строки).")

    # 4. Печатаем вклад каждого агента (идём по событиям workflow).
    print("\n=== Ход каждого агента ===")
    for event in result:
        if event.type == "executor_completed" and event.executor_id and event.executor_id != "input-conversation":
            data = event.data
            resp = data[-1] if isinstance(data, list) else data
            print(f"\n[{event.executor_id}]:", resp)


if __name__ == "__main__":
    asyncio.run(main())