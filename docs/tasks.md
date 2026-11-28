# Задачи / прогресс (ветка `autogen`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, agent-framework, OpenRouter, hello-world.
- [x] **Этап 1. Ядро** — Agent / Message / AgentSession, многоходовой диалог (`examples/01_core.py`).
- [x] **Этап 2. Инструменты** — `@tool`, function calling (`examples/02_tools.py`).
- [x] **Этап 3. Банда (Workflow)** — `SequentialBuilder`, developer → reviewer (`examples/03_workflow.py`).
- [ ] **Этап 4. Проект «Калькулятор»** — перенос примера из crewai.
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, checkpointing, memory.

## Текущая задача
Следующий шаг — **Этап 4**: проект «Калькулятор» (перенос примера из crewai).

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` упирается в rate limit (429).
  Рабочая free-модель с tools: `nvidia/nemotron-3-ultra-550b-a55b:free`
  (сейчас `MODEL` в `.env` переключён на неё).
- `load_dotenv(override=True)` обязателен: в системе висит старая
  `OPENROUTER_API_KEY`, которая иначе перебивает ключ из `.env`.