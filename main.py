r"""Hello-world на AutoGen через OpenRouter.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe main.py
"""

import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()


async def main() -> None:
    client = OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
        # OpenRouter-модель не OpenAI, поэтому описываем её возможности явно:
        model_info={
            "vision": False,
            "function_calling": False,
            "json_output": False,
            "structured_output": False,
            "family": "unknown",
        },
    )

    agent = AssistantAgent(name="assistant", model_client=client)
    result = await agent.run(task="Ответь одним предложением: что такое AutoGen?")

    print(result.messages[-1].content)
    await client.close()


if __name__ == "__main__":
    asyncio.run(main())