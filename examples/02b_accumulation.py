r"""Этап 2b. Накопление состояния — по-простому, без LLM.

Идея в двух полях состояния:
  - `note`    — как ДОСКА: написали, потом СТЁРЛИ и написали заново. Остаётся
                только последняя запись. Это «перезапись» (функции объединения нет).
  - `history` — как БЛОКНОТ: каждую запись ДОПИСЫВАЕМ на новую строчку.
                Старое не стирается. Это «накопление» (есть функция объединения `add`).

Как это устроено в коде: функция объединения — это ВТОРОЙ аргумент в
`Annotated[тип, функция]`. Она решает, что делать со старым значением, когда
в поле пишут новое. (В документации LangGraph эту функцию называют «reducer».)

Два узла идут друг за другом:
  узел "первый"  -> узел "второй"

Каждый узел пишет в оба поля. Смотрим, что получилось в конце.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\02b_accumulation.py
"""

from typing import Annotated

from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict


def add(a: list, b: list) -> list:
    """Функция объединения: старое + новое (дописывать, а не заменять)."""
    return a + b


class State(TypedDict):
    note: str                            # без функции объединения -> ПЕРЕЗАПИСЬ
    history: Annotated[list[str], add]   # с функцией объединения add -> НАКОПЛЕНИЕ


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