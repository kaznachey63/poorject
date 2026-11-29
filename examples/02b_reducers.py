r"""Этап 2b. Reducers — по-простому, без LLM.

Идея в двух полях состояния:
  - `note`    — как ДОСКА: написали, потом СТЁРЛИ и написали заново. Остаётся
                только последняя запись. Это «перезапись» (reducer нет).
  - `history` — как БЛОКНОТ: каждую запись ДОПИСЫВАЕМ на новую строчку.
                Старое не стирается. Это «накопление» (reducer `add`).

Два узла идут друг за другом:
  узел "первый"  -> узел "второй"

Каждый узел пишет в оба поля. Смотрим, что получилось в конце.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\02b_reducers.py
"""

from typing import Annotated

from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict


def add(a: list, b: list) -> list:
    """Правило «дописывать»: старое + новое (а не заменять)."""
    return a + b


class State(TypedDict):
    note: str                            # без reducer  -> ПЕРЕЗАПИСЬ
    history: Annotated[list[str], add]   # с reducer add -> НАКОПЛЕНИЕ


def first(state: State) -> State:
    """Первый узел: пишет свою запись в оба поля."""
    return {
        "note": "первый узел что-то записал",
        "history": ["первый узел что-то записал"],
    }


def second(state: State) -> State:
    """Второй узел: пишет свою запись в оба поля."""
    return {
        "note": "второй узел что-то записал",
        "history": ["второй узел что-то записал"],
    }


def build_graph():
    graph = StateGraph(State)
    graph.add_node("первый", first)
    graph.add_node("второй", second)
    graph.add_edge(START, "первый")
    graph.add_edge("первый", "второй")
    graph.add_edge("второй", END)
    return graph.compile()


def main() -> None:
    app = build_graph()

    start = {"note": "", "history": []}
    print("СТАРТ:", start)
    print("-" * 50)

    # stream_mode="values" показывает ПОЛНОЕ состояние после каждого узла.
    for state in app.stream(start, stream_mode="values"):
        print("состояние:", state)

    print("-" * 50)
    final = app.invoke(start)
    print("\nИТОГ:")
    print(f"  note    = {final['note']!r}")
    print("            ^ осталось только последнее (доска СТЁРЛАСЬ)")
    print(f"  history = {final['history']}")
    print("            ^ сохранились ОБЕ записи (блокнот ДОПИСАЛСЯ)")


if __name__ == "__main__":
    main()