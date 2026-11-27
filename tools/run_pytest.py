"""Кастомный инструмент QA: запускает pytest и возвращает результат.

Подключается к агенту через `custom:run_pytest` в crew.jsonc.
"""

import subprocess
import sys
from pathlib import Path

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class RunPytestInput(BaseModel):
    path: str = Field(
        default="calculator",
        description="Каталог с тестами для запуска pytest (по умолчанию calculator/).",
    )


class RunPytestTool(BaseTool):
    name: str = "Run Pytest"
    description: str = (
        "Запускает pytest в указанном каталоге (по умолчанию calculator/) "
        "и возвращает код возврата, stdout и stderr. "
        "Используй, чтобы проверить, что написанные тесты проходят."
    )
    args_schema: type[BaseModel] = RunPytestInput

    def _run(self, path: str = "calculator") -> str:
        target = Path(path).resolve()
        if not target.exists():
            return f"Ошибка: каталог не найден: {target}"

        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", str(target), "-v"],
                capture_output=True,
                text=True,
                timeout=120,
            )
        except subprocess.TimeoutExpired:
            return "Ошибка: pytest превысил таймаут 120 секунд."

        return (
            f"returncode={result.returncode}\n"
            f"STDOUT:\n{result.stdout}\n"
            f"STDERR:\n{result.stderr}"
        )