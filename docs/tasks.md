# Задачи / прогресс (ветка `autogen`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, autogen, OpenRouter, hello-world.
- [ ] **Этап 1. Ядро (`autogen-core`)** — Agent/Message/Runtime, без Team.
- [ ] **Этап 2. AgentChat + Tools** — function calling, termination.
- [ ] **Этап 3. Банда (Team)** — RoundRobin / Selector, роли.
- [ ] **Этап 4. Проект «Калькулятор»** — перенос примера из crewai.
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, structured output, memory.

## Текущая задача
Следующий шаг — **Этап 1**: минимальный пример на `autogen-core`
(понять Agent/Message/ModelClient изнутри).

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` — без function calling
  (в `model_info` стоит `function_calling: False`). Для этапов с инструментами
  понадобится модель с function calling.