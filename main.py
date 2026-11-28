r"""Hello-world на Microsoft Agent Framework через OpenRouter.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe main.py
"""

import asyncio
import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv(override=True)


async def main() -> None:
    client = OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="assistant",
        client=client,
        instructions="Ты дружелюбный помощник. Отвечай кратко, одним предложением.",
    )

    result = await agent.run("Ответь одним предложением: что такое Microsoft Agent Framework?")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())