r"""Этап 2. Несколько узлов + ветвление (conditional edges) на LangGraph.

Один файл, как просил. Граф уже не прямая линия, а развилка:

    START -> classify -> (условие) -> math_agent  -> END
                                 \-> general_agent -> END

Узел `classify` смотрит на вопрос и решает, математика это или общий вопрос.
Conditional edge (`add_conditional_edges`) направляет поток в нужного агента.
Каждый агент — отдельный узел со своей инструкцией.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\02_branching.py
"""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

load_dotenv(override=True)


# Состояние графа — что течёт между узлами.
# category — метка, которую ставит classify; answer — итоговый ответ.
class State(TypedDict):
    question: str
    category: str
    answer: str


def make_llm() -> ChatOpenAI:
    """Общая чат-модель через OpenRouter (все узлы используют одну)."""
    return ChatOpenAI(
        model=os.environ["MODEL"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
    )


def classify(state: State) -> State:
    """Узел-маршрутизатор: определяет, математика это или общий вопрос."""
    llm = make_llm()
    system = (
        "Ты классификатор. Ответь ровно одним словом: 'math', если вопрос про "
        "математику/вычисления/числа, иначе 'general'."
    )
    reply = llm.invoke([SystemMessage(content=system), HumanMessage(content=state["question"])])
    category = reply.content.strip().lower()
    if "math" in category:
        category = "math"
    else:
        category = "general"
    return {"category": category}


def math_agent(state: State) -> State:
    """Узел для математических вопросов."""
    llm = make_llm()
    system = "Ты математик. Реши задачу и покажи шаги кратко."
    reply = llm.invoke([SystemMessage(content=system), HumanMessage(content=state["question"])])
    return {"answer": reply.content}


def general_agent(state: State) -> State:
    """Узел для общих вопросов."""
    llm = make_llm()
    system = "Ты дружелюбный помощник. Отвечай кратко и по делу."
    reply = llm.invoke([SystemMessage(content=system), HumanMessage(content=state["question"])])
    return {"answer": reply.content}


def route_by_category(state: State) -> str:
    """Функция-условие для conditional edge: возвращает имя следующего узла."""
    return "math_agent" if state["category"] == "math" else "general_agent"


def build_graph():
    """Собирает граф с развилкой и компилирует."""
    graph = StateGraph(State)
    graph.add_node("classify", classify)
    graph.add_node("math_agent", math_agent)
    graph.add_node("general_agent", general_agent)

    graph.add_edge(START, "classify")
    graph.add_conditional_edges(
        "classify",        # откуда
        route_by_category, # условие (возвращает имя узла)
        {"math_agent": "math_agent", "general_agent": "general_agent"},  # карта путей
    )
    graph.add_edge("math_agent", END)
    graph.add_edge("general_agent", END)
    return graph.compile()


def main() -> None:
    app = build_graph()

    # --- ПОКАЗЫВАЕМ ГРАФ ---
    # Mermaid-код: можно скопировать на https://mermaid.live и увидеть схему.
    print("=== ГРАФ (Mermaid) ===")
    print(app.get_graph().draw_mermaid())
    # PNG-картинка рядом со скриптом (открыть любым просмотрщиком).
    png_path = os.path.join(os.path.dirname(__file__), "02_branching_graph.png")
    with open(png_path, "wb") as f:
        f.write(app.get_graph().draw_mermaid_png())
    print(f"=== PNG сохранён: {png_path} ===\n")

    print("Спрашивай (или 'exit'). Попробуй 'сколько будет 17*23' и 'кто такой Пушкин':\n")
    while True:
        question = input("Ты: ").strip()
        if question.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if not question:
            continue
        result = app.invoke({"question": question, "category": "", "answer": ""})
        print(f"[{result['category']}] Бот: {result['answer']}\n")


if __name__ == "__main__":
    main()