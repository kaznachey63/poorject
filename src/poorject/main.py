"""Flow по уставу CrewAI: цикл «разработка <-> QA» + коммитер.

Граф:
    begin -> develop -> review -> decide
        decide == "fix"  -> fix -> recheck -> decide2
        decide == "done" -> commit -> report
    (цикл повторяется, пока QA не одобрит или не упрёмся в лимит итераций)

Шаги вызывают ТЕ ЖЕ агенты, что и crew.jsonc (через load_agent), по одному.
Финал — коммитер фиксирует код в git.

Запуск:
    crewai run                       # CLI/AMP находит src/poorject/main.py (type=flow)
    crewai run --inputs '{"tz": "..."}'
    python src/poorject/main.py      # локально, без CLI
    crewai flow plot                 # визуализация графа
"""

from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel

from crewai.flow import Flow, listen, router, start
from crewai.project import load_agent

# Корень проекта: .../src/poorject/main.py -> parents[2] = корень репозитория.
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _load_env() -> None:
    """Подхватить .env при прямом запуске (crewai run делает это сам)."""
    env = PROJECT_ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


# Те же агенты, что в crew.jsonc (по одному — нужны для цикла).
dev = load_agent("agents/python-developer.jsonc", project_root=str(PROJECT_ROOT))
qa = load_agent("agents/auto-qa-engineer.jsonc", project_root=str(PROJECT_ROOT))
committer = load_agent("agents/git-committer.jsonc", project_root=str(PROJECT_ROOT))

MAX_ITER = 3


class CalculatorState(BaseModel):
    """Состояние flow: ТЗ на входе, код/ревью/коммит — по ходу."""

    tz: str = (
        "Калькулятор: add, subtract, multiply, divide; целые и десятичные; "
        "деление на ноль -> ошибка."
    )
    code: str = ""
    review: str = ""
    iterations: int = 0
    committed: str = ""


class CalculatorFlow(Flow[CalculatorState]):
    """Цикл разработки с QA и финальным коммитом."""

    @start()
    def begin(self):
        _load_env()
        return self.state.tz

    @listen(begin)
    def develop(self, tz):
        prompt = (
            f"{tz}\n\n"
            "Запиши код ТОЛЬКО в файл calculator/calculator.py через FileWriterTool. "
            "Не создавай других файлов. В файле — только Python-код."
        )
        self.state.code = dev.kickoff(prompt).raw
        return self.state.code

    @listen(develop)
    def review(self, code):
        prompt = (
            "Ты QA в цикле разработки. Напиши тесты на pytest для этого кода и запиши "
            "ТОЛЬКО в файл calculator/test_calculator.py через FileWriterTool. "
            "Не создавай других файлов.\n"
            "Если в коде есть баги — явно и коротко перечисли, что исправить "
            "(это уйдёт разработчику). Если всё корректно — напиши в конце строку "
            "'ВСЕ ТЕСТЫ ПРОШЛИ'.\n\n"
            f"Код:\n{code}"
        )
        self.state.review = qa.kickoff(prompt).raw
        self.state.iterations += 1
        return self.state.review

    @router(review)
    def decide(self, review):
        return "done" if self._approved(review) else "fix"

    @listen("fix")
    def apply_fix(self, review):
        prompt = (
            "Ты разработчик в цикле. QA нашёл замечания — исправь ТОЛЬКО указанные "
            "проблемные блоки, не переписывай весь код. Верни исправленный код "
            "(он уйдёт QA на перепроверку).\n"
            f"Замечания QA:\n{review}\n\nТекущий код:\n{self.state.code}"
        )
        self.state.code = dev.kickoff(prompt).raw
        return self.state.code

    @listen(apply_fix)
    def recheck(self, code):
        prompt = (
            "Проверь код тестами и запиши тесты ТОЛЬКО в calculator/test_calculator.py "
            "через FileWriterTool. Не создавай других файлов.\n"
            "Если всё корректно — напиши в конце строку 'ВСЕ ТЕСТЫ ПРОШЛИ'.\n\n"
            f"Код:\n{code}"
        )
        self.state.review = qa.kickoff(prompt).raw
        self.state.iterations += 1
        return self.state.review

    @router(recheck)
    def decide2(self, review):
        return "done" if self._approved(review) else "fix"

    @listen("done")
    def commit(self):
        prompt = (
            "Код готов и тесты прошли. Закоммить изменения в git через инструмент "
            "Git Commit: файлы calculator/calculator.py и calculator/test_calculator.py, "
            "сообщение 'Готовый калькулятор: код + тесты', push=true (отправь в origin). "
            "Верни хеш коммита и результат push."
        )
        self.state.committed = committer.kickoff(prompt).raw
        return self.state.committed

    @listen(commit)
    def report(self, committed):
        return self.state.committed or self.state.code

    def _approved(self, review: str) -> bool:
        if self.state.iterations >= MAX_ITER:
            return True
        low = review.lower()
        return "pass" in low or "все тесты" in low or "успешно" in low


def kickoff():
    """Entrypoint flow (по уставу). Запускает граф и возвращает финальный вывод."""
    return CalculatorFlow().kickoff()


def plot():
    """Сгенерировать HTML-визуализацию графа flow."""
    CalculatorFlow().plot("calculator_flow")


if __name__ == "__main__":
    result = kickoff()
    print("\n" + "=" * 50)
    print("FLOW ЗАВЕРШЁН")
    print("=" * 50)
    print(result)