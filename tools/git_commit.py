"""Кастомный инструмент коммитера: коммитит файлы в git.

Подключается к агенту через `custom:git_commit` в crew.jsonc.
"""

import subprocess

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class GitCommitInput(BaseModel):
    message: str = Field(
        default="Готовый калькулятор: код + тесты",
        description="Сообщение коммита (коротко, что сделано).",
    )
    files: list[str] = Field(
        default=["calculator"],
        description="Что коммитить: файлы или папки (по умолчанию calculator/).",
    )


class GitCommitTool(BaseTool):
    name: str = "Git Commit"
    description: str = (
        "Коммитит указанные файлы в git-репозиторий проекта. "
        "Используй В КОНЦЕ, когда код готов и тесты прошли: "
        "зафиксируй calculator/calculator.py и calculator/test_calculator.py."
    )
    args_schema: type[BaseModel] = GitCommitInput

    def _run(self, message: str = "update", files: list[str] | None = None) -> str:
        files = files or ["calculator"]
        try:
            add = subprocess.run(
                ["git", "add", *files],
                capture_output=True,
                text=True,
                timeout=60,
            )
            if add.returncode != 0:
                return f"Ошибка git add: {add.stderr.strip()}"

            commit = subprocess.run(
                ["git", "commit", "-m", message],
                capture_output=True,
                text=True,
                timeout=60,
            )
            out = (commit.stdout + commit.stderr).strip()
            if commit.returncode != 0 and "nothing to commit" in out.lower():
                return "Нечего коммитить (нет изменений)."
            return out or f"returncode={commit.returncode}"
        except FileNotFoundError:
            return "Ошибка: git не найден в системе."
        except subprocess.TimeoutExpired:
            return "Ошибка: git commit превысил таймаут 60 секунд."
        except Exception as e:  # noqa: BLE001
            return f"Ошибка git commit: {e}"