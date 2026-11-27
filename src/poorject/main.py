"""Flow по уставу CrewAI: обёртка над crew.jsonc (writer -> developer -> qa).

Структура (устав): src/<pkg>/main.py, entrypoint — kickoff().
Flow не переписывает банду, а запускает существующий JSON-crew из crew.jsonc
через load_crew и прокидывает его вывод дальше по графу.

Запуск:
    crewai run                       # CLI/AMP находит src/poorject/main.py (type=flow)
    crewai run --inputs '{"tz": "..."}'
    python src/poorject/main.py      # локально, без CLI
    crewai flow plot                 # визуализация графа в HTML
"""

from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel

from crewai.flow import Flow, listen, start
from crewai.project import load_crew

# Корень проекта: .../src/poorject/main.py -> parents[2] = корень репозитория.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CREW_JSON = PROJECT_ROOT / "crew.jsonc"
AGENTS_DIR = PROJECT_ROOT / "agents"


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


class CalculatorState(BaseModel):
    """Состояние flow: ТЗ на входе, результат crew — на выходе."""

    tz: str = (
        "Калькулятор: add, subtract, multiply, divide; целые и десятичные; "
        "деление на ноль -> ошибка."
    )
    result: str = ""


class CalculatorFlow(Flow[CalculatorState]):
    """Flow-обёртка над калькуляторным crew (crew.jsonc)."""

    @start()
    def run_crew(self):
        """Поднять crew из crew.jsonc и выполнить его (writer -> developer -> qa)."""
        _load_env()
        crew, default_inputs = load_crew(CREW_JSON, agents_dir=AGENTS_DIR)
        inputs = {**default_inputs, "tz": self.state.tz}
        output = crew.kickoff(inputs=inputs)
        self.state.result = output.raw
        return output

    @listen(run_crew)
    def report(self, output):
        """Финальный шаг: вернуть результат crew как вывод flow."""
        return self.state.result


def kickoff():
    """Entrypoint flow (по уставу). Запускает граф и возвращает финальный вывод."""
    flow = CalculatorFlow()
    return flow.kickoff()


def plot():
    """Сгенерировать HTML-визуализацию графа flow."""
    CalculatorFlow().plot("calculator_flow")


if __name__ == "__main__":
    result = kickoff()
    print("\n" + "=" * 50)
    print("FLOW ЗАВЕРШЁН")
    print("=" * 50)
    print(result)