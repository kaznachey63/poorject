r"""Этап 3. Инструменты (tools) + ReAct-агент на LangGraph.

До этого модель просто отвечала текстом. Теперь у неё есть РУКИ — инструменты.
Модель сама решает, когда их вызвать, получает результат и продолжает.

ReAct-цикл (Reason + Act):
    модель ──(нужен инструмент?)──> tools ──(результат)──> модель ──> END
                   │
                   └──(не нужен)──> END

- `@tool` — обычная функция становится инструментом (схема выводится сама).
- `bind_tools` — «прикручиваем» инструменты к модели.
- `ToolNode` — узел, который ИСПОЛНЯЕТ вызовы инструментов.
- `tools_condition` — готовое условие: идти в tools или заканчивать.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\03_tools.py
"""

from typing import Annotated

from datetime import datetime

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from typing_extensions import TypedDict

from llm import make_llm


# --- ИНСТРУМЕНТЫ ---------------------------------------------------------
# Декоратор @tool превращает функцию в инструмент. Докстринг = описание для модели.
@tool
def add(a: float, b: float) -> float:
    """Сложить два числа."""
    return a + b


@tool
def subtract(a: float, b: float) -> float:
    """Вычесть из первого числа второе."""
    return a - b


@tool
def multiply(a: float, b: float) -> float:
    """Умножить два числа."""
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Разделить первое число на второе."""
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b


@tool
def get_current_time() -> str:
    """Вернуть текущие дату и время (модель этого сама не знает)."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


TOOLS = [add, subtract, multiply, divide, get_current_time]


# --- СОСТОЯНИЕ -----------------------------------------------------------
# messages с reducer add_messages — история КОПИТСЯ (вот он, reducer из 2b!).
class State(TypedDict):
    messages: Annotated[list, add_messages]


# --- УЗЛЫ ----------------------------------------------------------------
def call_model(state: State) -> State:
    """Узел модели: смотрит на историю и решает — ответить или звать инструмент."""
    llm = make_llm().bind_tools(TOOLS)  # даём модели инструменты
    reply = llm.invoke(state["messages"])
    return {"messages": [reply]}


def build_graph():
    graph = StateGraph(State)
    graph.add_node("model", call_model)
    graph.add_node("tools", ToolNode(TOOLS))  # узел исполняет вызовы

    graph.add_edge(START, "model")
    # tools_condition: если модель попросила инструмент -> "tools", иначе -> END
    graph.add_conditional_edges("model", tools_condition)
    graph.add_edge("tools", "model")  # после инструмента снова к модели
    return graph.compile()


# --- ЗАПУСК --------------------------------------------------------------
def show_trace(app, question: str) -> None:
    """Прогоняет вопрос и печатает каждый шаг ReAct-цикла."""
    print(f"\nТы: {question}")
    seen = 0
    for chunk in app.stream({"messages": [HumanMessage(content=question)]}, stream_mode="values"):
        msgs = chunk["messages"]
        # печатаем только НОВЫЕ сообщения на этом шаге
        for m in msgs[seen:]:
            if isinstance(m, HumanMessage):
                continue
            if isinstance(m, AIMessage) and m.tool_calls:
                for tc in m.tool_calls:
                    print(f"  [модель] зовёт инструмент: {tc['name']}({tc['args']})")
            elif isinstance(m, ToolMessage):
                print(f"  [инструмент {m.name}] вернул: {m.content}")
            elif isinstance(m, AIMessage):
                print(f"  [модель] ответ: {m.content}")
        seen = len(msgs)


def main() -> None:
    app = build_graph()
    print("Спрашивай что угодно (или 'exit'). Пример: 'который сейчас час?'\n")
    while True:
        question = input("Ты: ").strip()
        if question.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if not question:
            continue
        show_trace(app, question)


if __name__ == "__main__":
    main()