# Задачи / прогресс (ветка `agent-framework`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, agent-framework, OpenRouter, hello-world.
- [x] **Этап 1. Ядро** — Agent / Message / AgentSession, многоходовой диалог (`examples/01_core.py`).
- [x] **Этап 2. Инструменты** — `@tool`, function calling (`examples/02_tools.py`).
- [x] **Этап 3. Банда (Workflow)** — `SequentialBuilder`, developer → reviewer → tester (`examples/03_workflow.py`).
- [x] **Этап 4. Проект «Калькулятор»** — банда developer → qa → committer, 7 тестов зелёные (`examples/04_calculator.py`).
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, checkpointing, memory.

## Текущая задача
Следующий шаг — **Этап 5**: human-in-the-loop, checkpointing, memory.

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` работает хорошо (следует инструкциям,
  function calling ок), но иногда rate limit (429) — подождать и повторить.
  `nvidia/nemotron-3-ultra-550b-a55b:free` — тоже free с tools, но хуже следует
  инструкциям (писала CI вместо калькулятора).
- `load_dotenv(override=True)` обязателен: в системе висит старая
  `OPENROUTER_API_KEY`, которая иначе перебивает ключ из `.env`.
- Для Этапа 4 нужен `pytest` в venv (`pip install pytest`) и `calculator/__init__.py`.
- `SequentialBuilder(..., chain_only_agent_responses=True)` — передавать ответы агентов по цепочке.