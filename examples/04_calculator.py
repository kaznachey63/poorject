r"""Этап 4 (v3). Калькулятор — банда с ВНУТРЕННИМ ЦИКЛОМ (code-based).

Цикл (детерминированный, управляется кодом — не хрупкий граф):
    technical_writer (ТЗ) -> developer (код) -> qa (тесты)
    -> ЦИКЛ: пока pytest падает -> developer исправляет -> снова pytest
    -> pytest зелёный -> committer (commit + push)

Почему code-based: free-модели (ernie/nemotron) в WorkflowBuilder (граф) не
вызывают инструменты надёжно. Код решает цикл — это надёжно и масштабируется
(больше агентов/задание — цикл тот же).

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
from dotenv import load_dotenv

load_dotenv(override=True)

ROOT = Path(__file__).resolve().parent.parent
MAX_ITER = 4  # защита от зацикливания


# ---------- Инструменты ----------
@tool
def write_file(path: str, content: str) -> str:
    """Записать файл по пути (относительно корня проекта)."""
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"Записан {path} ({len(content)} символов)"


@tool
def git_commit(message: str) -> str:
    """Закоммитить и запушить (от имени коммитера)."""
    subprocess.run(["git", "add", "-A"], cwd=ROOT, capture_output=True, text=True)
    subprocess.run(
        ["git", "commit", "-m", message, "--author=committer <committer@agent.local>"],
        cwd=ROOT, capture_output=True, text=True,
    )
    r = subprocess.run(["git", "push"], cwd=ROOT, capture_output=True, text=True)
    return (r.stdout + r.stderr)[-500:]


def run_pytest(path: str) -> tuple[bool, str]:
    """Прогнать pytest (код решает цикл, не LLM). Возвращает (ok, вывод)."""
    r = subprocess.run(
        [sys.executable, "-m", "pytest", path, "-q"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return r.returncode == 0, (r.stdout + r.stderr)[-1200:]


def make_client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )


async def main() -> None:
    writer = Agent(
        name="technical_writer",
        client=make_client(),
        instructions="Ты технический писатель. Напиши короткое ТЗ (3-4 строки): калькулятор с add, subtract, multiply, divide; деление на ноль — ошибка.",
    )
    developer = Agent(
        name="developer",
        client=make_client(),
        instructions="Ты python-developer. Создай/исправь calculator/calculator.py через инструмент write_file. Если дают замечания — исправь код.",
        tools=[write_file],
    )
    qa = Agent(
        name="qa",
        client=make_client(),
        instructions=(
            "Ты qa. Создай calculator/test_calculator.py через write_file (pytest). "
            "Тесты ТОЛЬКО на четыре функции: add, subtract, multiply, divide "
            "(и деление на ноль). НЕ добавляй factorial и другие функции — только эти четыре."
        ),
        tools=[write_file],
    )
    committer = Agent(
        name="committer",
        client=make_client(),
        instructions="Ты git-committer. Вызови git_commit с сообщением «feat: калькулятор + тесты».",
        tools=[git_commit],
    )

    # 1. ТЗ
    tz = str(await writer.run("Напиши ТЗ для калькулятора (add, subtract, multiply, divide)."))
    print("[technical_writer]:", tz)

    # 2. developer пишет код
    await developer.run(f"ТЗ:\n{tz}\nСоздай calculator/calculator.py через write_file.")
    print("[developer]: код записан")

    # 3. qa пишет тесты
    await qa.run("Создай calculator/test_calculator.py через write_file (pytest).")
    print("[qa]: тесты записаны")

    # 4. ВНУТРЕННИЙ ЦИКЛ: пока pytest падает — developer исправляет
    ok = False
    for i in range(1, MAX_ITER + 1):
        ok, out = run_pytest("calculator/test_calculator.py")
        print(f"[pytest {i}]:", "PASS ✅" if ok else "FAIL ❌")
        if ok:
            break
        print(f"[цикл {i}] -> developer исправляет по замечаниям pytest")
        await developer.run(f"Тесты падают. Вывод pytest:\n{out}\nИсправь calculator/calculator.py через write_file. Реализуй ВСЕ функции, которые импортируют тесты.")

    # 5. committer — ТОЛЬКО если тесты зелёные
    if ok:
        await committer.run("Вызови git_commit с сообщением «feat: калькулятор + тесты».")
        print("[committer]: готово (commit + push) ✅")
    else:
        print("❌ Тесты не прошли за MAX_ITER итераций — коммит НЕ делаю.")


if __name__ == "__main__":
    asyncio.run(main())