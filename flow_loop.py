"""Flow-прототип: цикл «разработка <-> QA» с исправлением.

Это демонстрация Flow (граф с циклом), в отличие от линейного crew.
Шаги вызывают ТЕХ ЖЕ агентов, что и crew.jsonc (через load_agent).

Запуск:
    .venv\\Scripts\\python.exe flow_loop.py

Логика:
    begin -> develop -> review -> decide
        decide == "fix"  -> fix -> recheck -> decide2
        decide == "done" -> finish
    (цикл повторяется, пока QA не одобрит или не упрёмся в лимит итераций)
"""

import os
from pathlib import Path

from pydantic import BaseModel

from crewai.flow import Flow, listen, router, start
from crewai.project.json_loader import load_agent

# .env (вручную, чтобы работало и без crewai CLI)
for _line in Path(".env").read_text(encoding="utf-8").splitlines():
    _line = _line.strip()
    if "=" in _line and not _line.startswith("#"):
        _k, _v = _line.split("=", 1)
        os.environ.setdefault(_k.strip(), _v.strip())

# Те же агенты, что в crew.jsonc
dev = load_agent("agents/python-developer.jsonc", project_root=".")
qa = load_agent("agents/auto-qa-engineer.jsonc", project_root=".")

MAX_ITER = 3


class CalcState(BaseModel):
    tz: str = (
        "Калькулятор: add, subtract, multiply, divide; целые и десятичные; "
        "деление на ноль -> ошибка."
    )
    code: str = ""
    review: str = ""
    iterations: int = 0


class CalcFlow(Flow[CalcState]):
    @start()
    def begin(self):
        return self.state.tz

    @listen(begin)
    def develop(self, tz):
        prompt = (
            f"{tz}\n\n"
            "Запиши код ТОЛЬКО в файл calculator/calculator.py через FileWriterTool. "
            "Не создавай никаких других файлов. В файле — только Python-код."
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
        if self._approved(review):
            return "done"
        return "fix"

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
            "через FileWriterTool. Не создавай других файлов.\n\n"
            f"Код:\n{code}"
        )
        self.state.review = qa.kickoff(prompt).raw
        self.state.iterations += 1
        return self.state.review

    @router(recheck)
    def decide2(self, review):
        if self._approved(review):
            return "done"
        return "fix"

    @listen("done")
    def finish(self):
        return self.state.code

    def _approved(self, review: str) -> bool:
        if self.state.iterations >= MAX_ITER:
            return True
        low = review.lower()
        return "pass" in low or "все тесты" in low or "успешно" in low


if __name__ == "__main__":
    flow = CalcFlow()
    result = flow.kickoff()
    print("\n" + "=" * 50)
    print("✅ FLOW ЗАВЕРШЁН")
    print(f"Итераций QA: {flow.state.iterations}")
    print("=" * 50)
    print("Финальный код (calculator/calculator.py):\n")
    print(result)