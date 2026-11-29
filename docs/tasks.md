# Tasks: прогресс по LangGraph

Отмечай галочкой пройденные этапы. Подробности — в `docs/roadmap.md`.

## Этапы

- [x] **Этап 0.** База / окружение (venv, пакеты, провайдер).
- [x] **Этап 1.** Hello-world и состояние (`examples/01_main.py`).
- [x] **Этап 2.** Несколько узлов и ветвление (`examples/02_branching.py`).
- [x] **Этап 2b.** Накопление состояния — функция объединения (`examples/02b_accumulation.py`).
- [x] **Этап 3.** Инструменты (tools) и ReAct-агент (`examples/03_tools.py`).
- [x] **Этап 4.** Память (`examples/04_memory.py`, checkpointer + thread_id).
- [x] **Этап 5.** Банда агентов (supervisor + роли, `examples/05_band.py`, `skills/*.md`).
- [x] **Этап 6.** Пилот «Калькулятор» — supervisor (`06_pilot.py`) + последовательный (`06b_sequential.py`), строгие роли, цикл pytest, commit+push.
- [ ] **Этап 7.** Продвинутое (HITL, streaming, subgraphs, time travel).

## Заметки

- Провайдер: `LLM_PROVIDER` в `.env` (groq / openrouter). Groq упирался в 429 — переключились на openrouter.
- Банды: `06_pilot.py` (supervisor, гибкий) и `06b_sequential.py` (конвейер, предсказуемый).
- Строгие роли: techwriter → developer → tester → committer (каждому свои инструменты).
- Железное разделение: `write_spec` (techwriter), `write_code` (developer, только calculator.py), `write_tests` (tester, только test_*.py), `git_commit` (committer).
- `write_file` ограничен папкой `calculator/` (агенты не трогают docs/examples).