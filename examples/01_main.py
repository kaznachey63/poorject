r"""Этап 1. Hello-world на LangGraph через OpenRouter (интерактивный).

Минимальный StateGraph: один узел (node) вызывает чат-модель.
В отличие от статичного примера, вопрос вводится вручную в консоли —
можно гонять много вопросов подряд, пока не введёшь `exit`.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\01_main.py
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

load_dotenv(override=True)


# Состояние графа — что течёт между узлами. Пока два поля.
class State(TypedDict):
    question: str
    answer: str


def ask_agent(state: State) -> State:
    """Узел графа: спрашивает у модели и кладёт ответ в состояние."""
    llm = ChatOpenAI(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )
    reply = llm.invoke([HumanMessage(content=state["question"])])
    return {"answer": reply.content}


def build_graph():
    """Собирает граф: START -> ask_agent -> END."""
    graph = StateGraph(State)
    graph.add_node("ask_agent", ask_agent)
    graph.add_edge(START, "ask_agent")
    graph.add_edge("ask_agent", END)
    return graph.compile()


def main() -> None:
    app = build_graph()
    print("Спрашивай что угодно (или 'exit' для выхода):\n")
    while True:
        question = input("Ты: ").strip()
        if question.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if not question:
            continue
        result = app.invoke({"question": question})
        print(f"Бот: {result['answer']}\n")


if __name__ == "__main__":
    main()