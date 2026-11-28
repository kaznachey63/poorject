# Задачи / прогресс (ветка `autogen`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, agent-framework, OpenRouter, hello-world.
- [x] **Этап 1. Ядро** — Agent / Message / AgentSession, многоходовой диалог (`examples/01_core.py`).
- [x] **Этап 2. Инструменты** — `@tool`, function calling (`examples/02_tools.py`).
- [ ] **Этап 3. Банда (Workflow)** — граф-оркестрация, роли.
- [ ] **Этап 4. Проект «Калькулятор»** — перенос примера из crewai.
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, checkpointing, memory.

## Текущая задача
Следующий шаг — **Этап 3**: «банда» агентов (Workflow, граф-оркестрация).

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` **поддерживает tools/tool_choice**
  (function calling работает, `model_info` в AF не нужен).
- `load_dotenv(override=True)` обязателен: в системе висит старая
  `OPENROUTER_API_KEY`, которая иначе перебивает ключ из `.env`.