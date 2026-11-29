# Tasks: прогресс по LangGraph

Отмечай галочкой пройденные этапы. Подробности — в `docs/roadmap.md`.

## Этапы

- [x] **Этап 0.** База / окружение (venv, пакеты, OpenRouter).
- [x] **Этап 1.** Hello-world и состояние (`examples/01_main.py` — интерактивный граф из одного узла).
- [x] **Этап 2.** Несколько узлов и ветвление (`examples/02_branching.py`).
- [x] **Этап 2b.** Накопление состояния — функция объединения (`examples/02b_accumulation.py`, «доска vs блокнот»).
- [x] **Этап 3.** Инструменты (tools) и ReAct-агент (`examples/03_tools.py`).
- [x] **Этап 4.** Память и состояние (`examples/04_memory.py`, checkpointer + thread_id).
- [x] **Этап 5.** Банда агентов (supervisor + роли, `examples/05_band.py`, `skills/*.md`).
- [x] **Этап 6.** Проект «Калькулятор» — пилот (supervisor + tools: write_file/read_file/list_files/run_pytest, `examples/06_pilot.py`).
- [ ] **Этап 7.** Продвинутое (HITL, streaming, subgraphs, time travel).

## Заметки

- Модель: `nvidia/nemotron-3-ultra-550b-a55b:free` (в `.env`, `MODEL`).
- Fallback model: `baidu/ernie-5.5-flash-preview:free`.
- OpenRouter отвечает, импорты `langgraph` / `langchain-openai` проверены.