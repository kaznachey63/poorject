# Задачи / прогресс (ветка `autogen`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, agent-framework, OpenRouter, hello-world.
- [ ] **Этап 1. Ядро** — Agent / ChatMessage / Thread, многоходовой диалог.
- [ ] **Этап 2. Инструменты** — `@tool`, function calling.
- [ ] **Этап 3. Банда (Workflow)** — граф-оркестрация, роли.
- [ ] **Этап 4. Проект «Калькулятор»** — перенос примера из crewai.
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, checkpointing, memory.

## Текущая задача
Следующий шаг — **Этап 1**: минимальный пример на ядре MAF
(понять Agent / ChatMessage / Thread изнутри).

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` — без function calling.
  Для этапов с инструментами (2–4) понадобится модель с function calling.
- `load_dotenv(override=True)` обязателен: в системе висит старая
  `OPENROUTER_API_KEY`, которая иначе перебивает ключ из `.env`.