r"""Этап 2. Инструменты (@tool) в Microsoft Agent Framework.

Агент получает функцию-инструмент и сам решает, когда её вызвать
(function calling). Инструмент описывается обычной функцией с type-подсказками
и docstring — схема выводится автоматически.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\02_tools.py
"""

import asyncio
import os

from agent_framework import Agent, tool
from agent_framework.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv(override=True)


# 1. Инструмент — обычная функция с типами и docstring.
@tool
def add(a: int, b: int) -> int:
    """Сложить два целых числа и вернуть результат."""
    return a + b


async def main() -> None:
    client = OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )

    # 2. Агент с инструментом — он сам выберет, звать ли add().
    agent = Agent(
        name="assistant",
        client=client,
        instructions="Ты помощник. Если нужны вычисления — используй инструмент add.",
        tools=[add],
    )

    result = await agent.run("Сколько будет 17 + 25? Обязательно используй инструмент add.")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())