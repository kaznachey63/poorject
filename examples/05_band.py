r"""Этап 5. Банда агентов (multi-agent): supervisor + роли.

Четыре агента с разными ролями работают над одной задачей, а SUPERVISOR решает,
кто следующий и когда закончить:

    START -> supervisor ─┬─> techwriter ─┐
                         ├─> developer ─┼─> (обратно к supervisor)
                         ├─> tester    ─┤
                         ├─> committer ─┘
                         └─> FINISH -> END

Что здесь сходится вместе:
- SKILL: каждая роль — это инструкция `skills/<роль>.md` (в SystemMessage).
- КОНТЕКСТ: выход одного агента кладётся в state, следующий его видит
  (аналог `context=[...]` в CrewAI).
- ПАМЯТЬ: сюда можно сверху накинуть checkpointer (этап 4) — но здесь банда
  работает в рамках одного запуска.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\05_band.py
"""

import os
from typing import Annotated

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from llm import make_llm


# --- SKILL: загрузка инструкции из .md -----------------------------------
SKILLS_DIR = os.path.join(os.path.dirname(__file__), "..", "skills")


def load_skill(name: str) -> str:
    """Читает skill = инструкцию из файла skills/<name>.md."""
    path = os.path.join(SKILLS_DIR, f"{name}.md")
    with open(path, encoding="utf-8") as f:
        return f.read()


# --- СОСТОЯНИЕ -----------------------------------------------------------
class State(TypedDict):
    task: str                       # общая задача банды
    messages: Annotated[list, add_messages]  # вклад агентов (КОПИТСЯ)
    next: str                       # решение supervisor: кто следующий
    steps: int                      # счётчик ходов (защита от зацикливания)


WORKERS = ["techwriter", "developer", "tester", "committer"]
MAX_STEPS = 6


# --- SUPERVISOR ----------------------------------------------------------
def supervisor(state: State) -> State:
    """Решает, кто следующий, или заканчивает работу (FINISH)."""
    steps = state.get("steps", 0) + 1
    if steps > MAX_STEPS:
        return {"next": "FINISH", "steps": steps}

    llm = make_llm()
    system = (
        "Ты СУПЕРВАЙЗЕР банды агентов. Решай, кто следующий.\n"
        "Агенты:\n"
        "- techwriter — пишет ТЗ/спецификацию;\n"
        "- developer — пишет код;\n"
        "- tester — пишет тесты;\n"
        "- committer — подводит итог и предлагает сообщение коммита.\n"
        "Порядок: techwriter, затем developer, затем tester, затем committer. "
        "Если всё уже сделано — ответь FINISH.\n"
        "Ответь РОВНО одним словом: techwriter, developer, tester, committer или FINISH."
    )
    history = "\n".join(f"- {m.type}: {m.content}" for m in state["messages"]) or "(пока пусто)"
    user = f"Задача: {state['task']}\n\nЧто уже сделано:\n{history}\n\nКто следующий?"
    reply = llm.invoke([SystemMessage(content=system), HumanMessage(content=user)])

    decision = reply.content.strip().lower()
    for worker in WORKERS:
        if worker in decision:
            return {"next": worker, "steps": steps}
    return {"next": "FINISH", "steps": steps}


def route(state: State) -> str:
    """Условное ребро от supervisor: имя узла или FINISH."""
    return state["next"]


# --- РАБОЧИЕ АГЕНТЫ ------------------------------------------------------
def make_worker(role: str):
    """Создаёт узел-агента с ролью (skill из .md)."""

    def worker(state: State) -> State:
        llm = make_llm()
        skill = load_skill(role)  # SKILL: инструкция роли
        system = f"{skill}\n\nТы в банде агентов. Общая задача: {state['task']}"

        history = "\n".join(f"- {m.type}: {m.content}" for m in state["messages"]) or "(пока пусто)"
        user = f"Что сделано до тебя:\n{history}\n\nСделай свой ход как {role}."

        reply = llm.invoke([SystemMessage(content=system), HumanMessage(content=user)])
        # КОНТЕКСТ: вклад агента кладём в state с меткой роли.
        return {"messages": [AIMessage(content=f"[{role}] {reply.content}")]}

    return worker


# --- СБОРКА ГРАФА --------------------------------------------------------
def build_graph():
    graph = StateGraph(State)
    graph.add_node("supervisor", supervisor)
    for role in WORKERS:
        graph.add_node(role, make_worker(role))

    graph.add_edge(START, "supervisor")
    graph.add_conditional_edges(
        "supervisor",
        route,
        {
            "techwriter": "techwriter",
            "developer": "developer",
            "tester": "tester",
            "committer": "committer",
            "FINISH": END,
        },
    )
    for role in WORKERS:
        graph.add_edge(role, "supervisor")  # после агента — снова к supervisor
    return graph.compile()


def main() -> None:
    app = build_graph()
    print("Дай задачу банде (или 'exit'). Пример: 'Функция add(a, b) на Python'.\n")

    while True:
        task = input("Задача: ").strip()
        if task.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if not task:
            continue

        print("\n=== ХОД БАНДЫ ===")
        seen = 0
        final = None
        for chunk in app.stream(
            {"task": task, "messages": [], "next": "", "steps": 0},
            config={"recursion_limit": 30},
            stream_mode="values",
        ):
            msgs = chunk["messages"]
            for m in msgs[seen:]:
                if isinstance(m, AIMessage):
                    print(f"\n{m.content}")
            seen = len(msgs)
            final = chunk
        print("\n=== ГОТОВО ===")
        print(f"(ходов supervisor'а: {final['steps']})")


if __name__ == "__main__":
    main()