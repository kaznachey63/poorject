r"""Логика графа для этапа 1 (родной модуль, подтягивается точкой входа).

Здесь живёт «внутренняя кухня»: состояние графа, инструкции модели и сборка
StateGraph. Точка входа `01_main.py` импортирует отсюда `build_graph` —
это и есть «родное» соединение (свой файл логики, а не tools/agents).

Запуск — только через точку входа: examples\01_main.py
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

load_dotenv(override=True)


# Инструкция модели — живёт здесь, в файле логики (можно менять отдельно от кода запуска).
SYSTEM_PROMPT = (
    "Ты дружелюбный помощник. Отвечай кратко и по делу, одним-двумя предложениями."
)


# Состояние графа — что течёт между узлами.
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
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=state["question"]),
    ]
    reply = llm.invoke(messages)
    return {"answer": reply.content}


def build_graph():
    """Собирает граф: START -> ask_agent -> END."""
    graph = StateGraph(State)
    graph.add_node("ask_agent", ask_agent)
    graph.add_edge(START, "ask_agent")
    graph.add_edge("ask_agent", END)
    return graph.compile()