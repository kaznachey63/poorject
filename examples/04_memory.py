r"""Этап 4. Память (persistence): checkpointer + thread_id.

До этого каждый вопрос был «с чистого листа» — граф ничего не помнил.
Теперь добавляем ПАМЯТЬ:

- `MemorySaver` (checkpointer) — сохраняет состояние графа после каждого шага.
- `thread_id` — «поток»: отдельная лента памяти. Разные thread_id = разные диалоги.

Как это работает: при `invoke(..., config)` с `thread_id` LangGraph сначала
ПОДНИМАЕТ сохранённое состояние этого потока, докидывает новое сообщение
(функция объединения add_messages), прогоняет граф и снова сохраняет.

Итог: модель помнит, что ты говорил раньше — в рамках одного thread_id.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\04_memory.py

Команды в консоли:
    exit        — выйти
    новый поток — начать новый диалог (новый thread_id, память с нуля)
"""

from typing import Annotated

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from llm import make_llm


SYSTEM_PROMPT = "Ты дружелюбный помощник. Отвечай кратко. Помни, что тебе говорили."


# messages с функцией объединения add_messages — история КОПИТСЯ.
class State(TypedDict):
    messages: Annotated[list, add_messages]


def call_model(state: State) -> State:
    """Узел модели: отвечает, видя ВСЮ историю потока."""
    llm = make_llm()
    messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
    reply = llm.invoke(messages)
    return {"messages": [reply]}


def build_graph():
    graph = StateGraph(State)
    graph.add_node("model", call_model)
    graph.add_edge(START, "model")
    graph.add_edge("model", END)
    # ВОТ ОНА, ПАМЯТЬ: передаём checkpointer при компиляции.
    return graph.compile(checkpointer=MemorySaver())


def main() -> None:
    app = build_graph()

    thread_num = 1
    config = {"configurable": {"thread_id": f"kaznachey-{thread_num}"}}
    print("Граф ПОМНИТ в рамках потока. Скажи 'новый поток' — начнём с чистого листа.")
    print(f"[поток: kaznachey-{thread_num}]\n")

    while True:
        question = input("Ты: ").strip()
        if question.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if question.lower() in {"новый поток", "new"}:
            thread_num += 1
            config = {"configurable": {"thread_id": f"kaznachey-{thread_num}"}}
            print(f"[новый поток: kaznachey-{thread_num} — память с нуля]\n")
            continue
        if not question:
            continue

        result = app.invoke({"messages": [HumanMessage(content=question)]}, config)
        answer = result["messages"][-1].content
        # len(result["messages"]) — сколько всего сообщений накоплено в этом потоке.
        print(f"Бот: {answer}")
        print(f"     (в памяти потока: {len(result['messages'])} сообщений)\n")


if __name__ == "__main__":
    main()