r"""Этап 2b. Reducers — как состояние НАКАПЛИВАЕТСЯ, а не перезаписывается.

⏸ ПАУЗА: пример работает, но Казначею пока не наглядно — разобрать позже,
   пошагово и (возможно) интерактивно. Не удалять.

Главная идея: поле в State может либо ЗАТИРАТЬСЯ новым значением (по умолчанию),
либо КОПИТЬ значения через reducer.

- `messages: Annotated[list, add_messages]` — reducer: каждое новое сообщение
  ДОБАВЛЯЕТСЯ в конец списка (а не заменяет его).
- `log: Annotated[list[str], add]` — reducer `add`: списки складываются.
- `note: str` — БЕЗ reducer: каждое присваивание перезаписывает предыдущее.

Граф:
    START -> setup -> answer -> END

`setup` кладёт System+Human сообщения, `answer` зовёт модель по ВСЕЙ истории и
добавляет ответ. Благодаря `add_messages` модель видит оба сообщения, а не только
последнее.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\02b_reducers.py
"""

from typing import Annotated

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from llm import make_llm


def add(a: list, b: list) -> list:
    """Reducer-функция: как складывать старое и новое значение поля."""
    return a + b


# Состояние графа.
# messages и log — с reducers (накопление), note — без reducer (перезапись).
class State(TypedDict):
    question: str
    messages: Annotated[list, add_messages]
    log: Annotated[list[str], add]
    note: str


def setup(state: State) -> State:
    """Кладём инструкцию + вопрос. add_messages ДОПИШЕТ их в историю."""
    return {
        "messages": [
            SystemMessage(content="Ты отвечаешь кратко, одним предложением."),
            HumanMessage(content=state["question"]),
        ],
        "log": ["setup: добавлены System + Human"],
        "note": "я из setup",
    }


def answer(state: State) -> State:
    """Зовём модель по ВСЕЙ накопленной истории, ответ дописываем reducer'ом."""
    reply = make_llm().invoke(state["messages"])
    return {
        "messages": [reply],  # add_messages допишет AIMessage в конец
        "log": ["answer: добавлен ответ модели"],
        "note": "я из answer",  # без reducer — ЗАТРЁТ "я из setup"
    }


def build_graph():
    graph = StateGraph(State)
    graph.add_node("setup", setup)
    graph.add_node("answer", answer)
    graph.add_edge(START, "setup")
    graph.add_edge("setup", "answer")
    graph.add_edge("answer", END)
    return graph.compile()


def main() -> None:
    app = build_graph()
    result = app.invoke(
        {"question": "Что такое reducer одним предложением?", "messages": [], "log": [], "note": ""}
    )

    print("=== messages (reducer add_messages — НАКОПЛЕНИЕ) ===")
    for m in result["messages"]:
        print(f"  [{type(m).__name__}] {m.content}")
    print(f"  всего сообщений: {len(result['messages'])}  (System + Human + AI)")

    print("\n=== log (reducer add — НАКОПЛЕНИЕ) ===")
    for line in result["log"]:
        print(f"  - {line}")

    print("\n=== note (БЕЗ reducer — ПЕРЕЗАПИСЬ) ===")
    print(f"  note = {result['note']!r}  (setup затёрт answer'ом)")


if __name__ == "__main__":
    main()