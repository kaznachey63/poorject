r"""Этап 1. Ядро Microsoft Agent Framework.

Демонстрирует три базовые сущности:
- Message       — единый тип сообщения (роли user/assistant/system/tool).
- Agent         — агент с инструкциями и клиентом к модели.
- AgentSession  — состояние диалога (thread): агент помнит предыдущие ходы.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\01_core.py
"""

import asyncio
import os

from agent_framework import Agent, AgentSession, Message
from agent_framework.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv(override=True)


def make_client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )


async def main() -> None:
    # 1. Message — единый тип сообщения с ролью.
    user_msg = Message(role="user", contents=["Меня зовут Казначей. Запомни это имя."])
    print("Message:", user_msg.role, "->", user_msg.contents[0])

    # 2. Agent + AgentSession (thread) — держит контекст диалога.
    agent = Agent(
        name="assistant",
        client=make_client(),
        instructions="Ты дружелюбный помощник. Отвечай кратко, одним предложением.",
    )
    session = AgentSession()

    # Первый ход.
    r1 = await agent.run(user_msg, session=session)
    print("Агент (1):", r1)

    # Второй ход — проверяем, помнит ли имя (благодаря session).
    r2 = await agent.run("Как меня зовут?", session=session)
    print("Агент (2):", r2)


if __name__ == "__main__":
    asyncio.run(main())