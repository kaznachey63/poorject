r"""Hello-world на LangGraph через OpenRouter.

Минимальный StateGraph: один узел (node) вызывает чат-модель.
Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe main.py
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

load_dotenv(override=True)


# Состояние графа — что течёт между узлами. Пока одно поле.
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
    result = app.invoke({"question": "Ответь одним предложением: что такое LangGraph?"})
    print(result["answer"])


if __name__ == "__main__":
    main()