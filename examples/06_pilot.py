r"""Этап 6. Пилот «Калькулятор»: банда + РЕАЛЬНЫЕ инструменты (реальный проект).

Та же банда с супервизором (этап 5), но у агентов теперь есть РУКИ, и они
работают с РЕАЛЬНЫМ проектом (не песочница). ЖЕЛЕЗНОЕ разделение ролей:
- `write_code(content)` — developer пишет calculator.py;
- `write_tests(content)` — tester пишет test_calculator.py;
- `write_spec(content)` — techwriter пишет SPEC.md;
- `read_file(path)` / `list_files()` — чтение и список файлов;
- `run_pytest()` — tester запускает pytest;
- `git_commit(message)` — committer коммитит + пушит.

    START -> supervisor ─┬─> techwriter ─┐
                         ├─> developer ─┼─> (обратно к supervisor)
                         ├─> tester    ─┤
                         ├─> committer ─┘
                         └─> FINISH -> END

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\06_pilot.py
"""

import os
import subprocess
import sys
from typing import Annotated

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from llm import make_llm


# --- КОРЕНЬ ПРОЕКТА (реальный репозиторий) --------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKILLS_DIR = os.path.join(PROJECT_ROOT, "skills")

# Агентам разрешено писать ТОЛЬКО сюда (чтобы не трогали docs/, examples/ и т.п.).
WORKDIR = os.path.join(PROJECT_ROOT, "calculator")
os.makedirs(WORKDIR, exist_ok=True)


def load_skill(name: str) -> str:
    with open(os.path.join(SKILLS_DIR, f"{name}.md"), encoding="utf-8") as f:
        return f.read()


def _safe_path(path: str):
    """Нормализует путь внутри WORKDIR (calculator/). Защита от выхода."""
    p = path.replace("\\", "/").strip().lstrip("/")
    if p.startswith("calculator/"):
        p = p[len("calculator/"):]
    full = os.path.abspath(os.path.join(WORKDIR, p))
    if full != WORKDIR and not full.startswith(WORKDIR + os.sep):
        return None
    return full


def _rel(full: str) -> str:
    return os.path.relpath(full, PROJECT_ROOT).replace("\\", "/")


# --- ИНСТРУМЕНТЫ ---------------------------------------------------------
def _write_in_workdir(filename: str, content: str) -> str:
    """Записать файл с фиксированным именем в calculator/."""
    full = os.path.join(WORKDIR, filename)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Записано: calculator/{filename} ({len(content)} символов)"


@tool
def write_code(content: str) -> str:
    """Записать РЕАЛИЗАЦИЮ в calculator/calculator.py (только код)."""
    return _write_in_workdir("calculator.py", content)


@tool
def write_tests(content: str) -> str:
    """Записать ТЕСТЫ в calculator/test_calculator.py (только тесты)."""
    return _write_in_workdir("test_calculator.py", content)


@tool
def write_spec(content: str) -> str:
    """Записать ТЗ в calculator/SPEC.md."""
    return _write_in_workdir("SPEC.md", content)


@tool
def read_file(path: str) -> str:
    """Прочитать файл из calculator/ (например 'calculator.py')."""
    full = _safe_path(path)
    if full is None:
        return "Ошибка: путь вне проекта"
    try:
        with open(full, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Файл не найден: {path}"
    except IsADirectoryError:
        return f"Это папка, а не файл: {path}"


@tool
def list_files() -> str:
    """Показать файлы в рабочей папке calculator/."""
    files = []
    for root, dirs, names in os.walk(WORKDIR):
        dirs[:] = [d for d in dirs if d not in {"__pycache__", ".pytest_cache"}]
        for n in names:
            if n.startswith("."):
                continue
            files.append(os.path.relpath(os.path.join(root, n), WORKDIR).replace("\\", "/"))
    return "Файлы (calculator/): " + (", ".join(files) if files else "(пусто)")


@tool
def run_pytest() -> str:
    """Запустить pytest в calculator/ и вернуть вывод (exit-код + хвост лога)."""
    try:
        r = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=WORKDIR,
            capture_output=True,
            text=True,
            timeout=180,
        )
    except Exception as e:
        return f"Ошибка запуска pytest: {e}"
    out = (r.stdout + r.stderr).strip()
    return f"exit={r.returncode}\n{out[-3000:]}"


@tool
def git_commit(message: str) -> str:
    """Реально закоммитить изменения в git и запушить (без лишних вопросов)."""
    try:
        subprocess.run(["git", "add", "-A"], cwd=PROJECT_ROOT, capture_output=True, text=True)
        r = subprocess.run(
            ["git", "-c", "user.email=committer@agent.local", "-c", "user.name=committer",
             "commit", "-q", "-m", message],
            cwd=PROJECT_ROOT, capture_output=True, text=True,
        )
        log = subprocess.run(["git", "log", "--oneline", "-1"], cwd=PROJECT_ROOT, capture_output=True, text=True)
        push = subprocess.run(["git", "push"], cwd=PROJECT_ROOT, capture_output=True, text=True)
        commit_line = log.stdout.strip() or (r.stdout + r.stderr).strip() or "нечего коммитить"
        push_note = "pushed" if push.returncode == 0 else f"push: {(push.stdout + push.stderr).strip()[:120]}"
        return f"commit: {commit_line} | {push_note}"
    except Exception as e:
        return f"Ошибка git_commit: {e}"


def run_pytest_code() -> tuple[bool, str]:
    """Прогон pytest КОДОМ (не LLM) в calculator/: возвращает (ok, вывод). Для цикла."""
    try:
        r = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=WORKDIR, capture_output=True, text=True, timeout=180,
        )
        return r.returncode == 0, (r.stdout + r.stderr)[-1500:]
    except Exception as e:
        return False, f"Ошибка запуска pytest: {e}"


TOOLS = [write_code, write_tests, write_spec, read_file, list_files, run_pytest, git_commit]
TOOL_MAP = {t.name: t for t in TOOLS}

# ЖЕЛЕЗНОЕ разделение: у каждого агента ТОЛЬКО его инструменты (как в crewai/maf).
# developer физически не может писать тесты (нет write_tests) или гонять pytest.
ROLE_TOOLS = {
    "techwriter": [write_spec, read_file, list_files],
    "developer": [write_code, read_file, list_files],            # только calculator.py
    "tester": [write_tests, read_file, list_files, run_pytest],  # только тесты + pytest
    "committer": [git_commit, read_file, list_files],            # только коммит
}


def exec_tool(tool_call: dict) -> str:
    """Исполняет один вызов инструмента, возвращает результат строкой."""
    fn = TOOL_MAP.get(tool_call["name"])
    if fn is None:
        return f"Ошибка: нет инструмента {tool_call['name']}"
    try:
        return str(fn.invoke(tool_call["args"]))
    except Exception as e:
        return f"Ошибка инструмента: {e}"


# --- СОСТОЯНИЕ -----------------------------------------------------------
class State(TypedDict):
    task: str
    messages: Annotated[list, add_messages]
    next: str
    steps: int


WORKERS = ["techwriter", "developer", "tester", "committer"]
MAX_STEPS = 8


# --- SUPERVISOR ----------------------------------------------------------
def supervisor(state: State) -> State:
    steps = state.get("steps", 0) + 1
    if steps > MAX_STEPS:
        return {"next": "FINISH", "steps": steps}

    llm = make_llm()
    system = (
        "Ты СУПЕРВАЙЗЕР банды. Решай, кто следующий.\n"
        "- techwriter — пишет ТЗ/спецификацию (write_spec SPEC.md);\n"
        "- developer — пишет код (write_code calculator.py);\n"
        "- tester — пишет тесты (write_tests) и ЗАПУСКАЕТ pytest (run_pytest), чинит по результату;\n"
        "- committer — коммитит (git_commit), когда тесты зелёные.\n"
        "Порядок: techwriter -> developer -> tester -> committer. "
        "Если тесты зелёные и всё готово — ответь FINISH.\n"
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
    return state["next"]


# --- РАБОЧИЙ АГЕНТ С ИНСТРУМЕНТАМИ ---------------------------------------
def make_worker(role: str):
    def worker(state: State) -> State:
        llm = make_llm().bind_tools(ROLE_TOOLS[role])
        skill = load_skill(role)
        system = (
            f"{skill}\n\nТы в банде. Общая задача: {state['task']}\n"
            "Пиши/читай файлы ТОЛЬКО через инструменты (реальный проект).\n"
            "Пиши ТОЛЬКО в папку calculator/ (например 'calculator.py' или 'test_calculator.py').\n"
            "Сначала вызови list_files, чтобы увидеть, что уже есть — не переписывай зря."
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
                        return {
                            "messages": [
                                AIMessage(
                                    content=f"[{role}] Ошибка модели при вызове инструмента: {str(e)[:200]}"
                                )
                            ]
                        }
            messages.append(reply)
            if not reply.tool_calls:
                break
            for tc in reply.tool_calls:
                print(f"  [{role}] зовёт {tc['name']}({tc['args']})")
                result = exec_tool(tc)
                print(f"  [{role}] {tc['name']} -> {result.splitlines()[0][:100]}")
                messages.append(ToolMessage(content=result, tool_call_id=tc["id"]))
                tool_summary.append(f"{tc['name']}: {result.splitlines()[0][:120]}")

        final_text = reply.content if not reply.tool_calls else "(агент сделал вызовы инструментов)"
        summary = "; ".join(tool_summary) if tool_summary else "инструменты не вызывались"
        return {"messages": [AIMessage(content=f"[{role}] {final_text}\n[инструменты] {summary}")]}

    return worker


# --- СБОРКА --------------------------------------------------------------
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
        graph.add_edge(role, "supervisor")
    return graph.compile()


def main() -> None:
    app = build_graph()
    print("Дай задачу банде (или 'exit'). Пример: 'Калькулятор add/sub/mul/div + тесты'.\n")
    print(f"(реальный проект: {PROJECT_ROOT})\n")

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
            config={"recursion_limit": 40},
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
        print(f"(файлы в проекте: {sorted(os.listdir(PROJECT_ROOT))})")


if __name__ == "__main__":
    main()