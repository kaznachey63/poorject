r"""Этап 4. Проект «Калькулятор» — банда агентов с инструментами.

Как в crewai, но на Microsoft Agent Framework:
    python-developer -> qa-engineer -> git-committer

Инструменты (реальные, с побочными эффектами):
    write_file   — записать файл (calculator/calculator.py, test_calculator.py)
    run_pytest   — запустить тесты
    git_commit   — закоммитить результат

ВНИМАНИЕ: git_commit реально коммитит в репозиторий (ветка agent-framework).

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\04_calculator.py
"""

import asyncio
import os
import subprocess
import sys
from pathlib import Path

from agent_framework import Agent, tool
from agent_framework.openai import OpenAIChatCompletionClient
from agent_framework.orchestrations import SequentialBuilder
from dotenv import load_dotenv

load_dotenv(override=True)

ROOT = Path(__file__).resolve().parent.parent


# ---------- Инструменты ----------
@tool
def write_file(path: str, content: str) -> str:
    """Записать файл по пути (относительно корня проекта)."""
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"Записан {path} ({len(content)} символов)"


@tool
def run_pytest(path: str) -> str:
    """Запустить pytest по файлу/папке и вернуть результат."""
    r = subprocess.run(
        [sys.executable, "-m", "pytest", path, "-q"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return (r.stdout + r.stderr)[-1500:]


@tool
def git_commit(message: str) -> str:
    """Закоммитить всё в репозиторий с сообщением (от имени коммитера)."""
    subprocess.run(["git", "add", "-A"], cwd=ROOT, capture_output=True, text=True)
    r = subprocess.run(
        ["git", "commit", "-m", message, "--author=committer <committer@agent.local>"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return (r.stdout + r.stderr)[-500:]


def make_client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )


async def main() -> None:
    developer = Agent(
        name="developer",
        client=make_client(),
        instructions=(
            "Ты python-developer. Через инструмент write_file создай файл "
            "calculator/calculator.py с функциями add, subtract, multiply, divide. "
            "Пиши полный код прямо в content."
        ),
        tools=[write_file],
    )
    qa = Agent(
        name="qa",
        client=make_client(),
        instructions=(
            "Ты qa-engineer. Через write_file создай calculator/test_calculator.py "
            "с тестами (pytest) для всех функций. Затем вызови run_pytest для "
            "calculator/test_calculator.py. Если тесты падают — исправь код через write_file "
            "и снова run_pytest."
        ),
        tools=[write_file, run_pytest],
    )
    committer = Agent(
        name="committer",
        client=make_client(),
        instructions="Ты git-committer. Вызови git_commit с сообщением «feat: калькулятор + тесты».",
        tools=[git_commit],
    )

    workflow = SequentialBuilder(
        name="calculator",
        participants=[developer, qa, committer],
        chain_only_agent_responses=True,
    ).build()

    result = await workflow.run(
        "Создай калькулятор (add, subtract, multiply, divide) с тестами и закоммить."
    )

    print("\n=== Ход каждого агента ===")
    for event in result:
        if event.type == "executor_completed" and event.executor_id and event.executor_id != "input-conversation":
            data = event.data
            resp = data[-1] if isinstance(data, list) else data
            print(f"\n[{event.executor_id}]:", resp)


if __name__ == "__main__":
    asyncio.run(main())