r"""Этап 6b. Пилот «Калькулятор» — ПОСЛЕДОВАТЕЛЬНЫЙ (фиксированный workflow).

Добивка пилота (не этап 7!). Тот же пилот, но БЕЗ LLM-супервизора — порядок
жёстко задан рёбрами графа (как Process.sequential в crewai):

    START -> techwriter -> developer -> tester -> fix_loop -> committer -> END

Три отличия от 06_pilot (супервизор):
1. ЗАДАЧА ЗАДАНА В КОДЕ (TASK ниже) — банда не спрашивает, сразу работает.
2. ЦИКЛ: пока pytest красный — developer переделывает (решает КОД, не LLM).
3. КОММИТ: committer реально коммитит (git_commit) в git, но ТОЛЬКО если зелено.

Работа с РЕАЛЬНЫМ проектом (не песочница): calculator/calculator.py и т.д.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\06b_sequential.py
"""

from typing import Annotated

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from importlib import import_module

_pilot = import_module("06_pilot")
TOOLS = _pilot.TOOLS
ROLE_TOOLS = _pilot.ROLE_TOOLS
exec_tool = _pilot.exec_tool
load_skill = _pilot.load_skill
run_pytest_code = _pilot.run_pytest_code
PROJECT_ROOT = _pilot.PROJECT_ROOT

from llm import make_llm


# --- ЗАДАЧА ЗАДАНА КОДОМ (банда не спрашивает) ----------------------------
TASK = (
    "Калькулятор: реализуй функции add(a, b) и sub(a, b) в calculator/calculator.py "
    "и напиши pytest-тесты в calculator/test_calculator.py (обычные и крайние случаи)."
)
MAX_ITER = 3  # сколько раз developer чинит, если тесты красные


# --- СОСТОЯНИЕ -----------------------------------------------------------
class State(TypedDict):
    task: str
    messages: Annotated[list, add_messages]


# --- АГЕНТ С ИНСТРУМЕНТАМИ (мини-ReAct) ----------------------------------
def make_worker(role: str):
    def worker(state: State) -> State:
        llm = make_llm().bind_tools(ROLE_TOOLS[role])
        skill = load_skill(role)
        system = (
            f"{skill}\n\nТы в банде. Общая задача: {state['task']}\n"
            "Пиши/читай файлы ТОЛЬКО через инструменты (реальный проект).\n"
            "Пиши ТОЛЬКО в папку calculator/ (например 'calculator.py' или 'test_calculator.py').\n"
            "Сначала вызови list_files, чтобы увидеть, что уже есть."
        )
        history = "\n".join(f"- {m.type}: {m.content}" for m in state["messages"]) or "(пока пусто)"
        messages = [
            SystemMessage(content=system),
            HumanMessage(content=f"Что сделано до тебя:\n{history}\n\nТвой ход как {role}."),
        ]

        tool_summary = []
        for _ in range(6):
            reply = None
            for attempt in range(2):
                try:
                    reply = llm.invoke(messages)
                    break
                except Exception as e:
                    if attempt == 1:
                        return {"messages": [AIMessage(content=f"[{role}] Ошибка модели: {str(e)[:200]}")]}
            messages.append(reply)
            if not reply.tool_calls:
                break
            for tc in reply.tool_calls:
                print(f"  [{role}] зовёт {tc['name']}({tc['args']})")
                result = exec_tool(tc)
                print(f"  [{role}] {tc['name']} -> {result.splitlines()[0][:100]}")
                messages.append(ToolMessage(content=result, tool_call_id=tc["id"]))
                tool_summary.append(f"{tc['name']}: {result.splitlines()[0][:120]}")

        final_text = reply.content if not reply.tool_calls else "(сделал вызовы инструментов)"
        summary = "; ".join(tool_summary) if tool_summary else "инструменты не вызывались"
        return {"messages": [AIMessage(content=f"[{role}] {final_text}\n[инструменты] {summary}")]}

    return worker


# --- ЦИКЛ: пока тесты красные — developer чинит (решает КОД) -------------
def ensure_green(state: State) -> State:
    ok, out = run_pytest_code()
    print(f"\n[pytest] {'PASS ✅' if ok else 'FAIL ❌'}")
    if ok:
        return {}

    for i in range(1, MAX_ITER + 1):
        print(f"[цикл {i}] -> developer исправляет по выводу pytest")
        fix = make_worker("developer")(
            {
                "task": state["task"],
                "messages": state["messages"]
                + [AIMessage(content=f"Тесты падают. Вывод pytest:\n{out}\nИсправь calculator.py через write_file.")],
            }
        )
        ok, out = run_pytest_code()
        print(f"[pytest {i}] {'PASS ✅' if ok else 'FAIL ❌'}")
        if ok:
            return {"messages": fix["messages"]}
    return {"messages": state["messages"] + [AIMessage(content="❌ Тесты не прошли за MAX_ITER — коммит не делаю.")]}


# --- СБОРКА: ФИКСИРОВАННЫЙ КОНВЕЙЕР + ЦИКЛ + КОММИТ ----------------------
def build_graph():
    graph = StateGraph(State)
    graph.add_node("techwriter", make_worker("techwriter"))
    graph.add_node("developer", make_worker("developer"))
    graph.add_node("tester", make_worker("tester"))
    graph.add_node("fix_loop", ensure_green)
    graph.add_node("committer", make_worker("committer"))

    graph.add_edge(START, "techwriter")
    graph.add_edge("techwriter", "developer")
    graph.add_edge("developer", "tester")
    graph.add_edge("tester", "fix_loop")     # цикл pytest -> developer
    graph.add_edge("fix_loop", "committer")  # committer коммитит, если зелено
    graph.add_edge("committer", END)
    return graph.compile()


def main() -> None:
    app = build_graph()
    print(f"Последовательный конвейер. Задача задана в коде:\n  {TASK}\n")
    print(f"(реальный проект: {PROJECT_ROOT})\n")

    print("=== ХОД БАНДЫ (последовательно) ===")
    seen = 0
    for chunk in app.stream(
        {"task": TASK, "messages": []},
        config={"recursion_limit": 30},
        stream_mode="values",
    ):
        msgs = chunk["messages"]
        for m in msgs[seen:]:
            if isinstance(m, AIMessage):
                print(f"\n{m.content}")
        seen = len(msgs)

    print("\n=== ГОТОВО ===")
    import os
    print(f"(файлы в проекте: {sorted(os.listdir(PROJECT_ROOT))})")


if __name__ == "__main__":
    main()