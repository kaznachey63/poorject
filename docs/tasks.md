# Задачи / прогресс (ветка `agent-framework`)

## Статус этапов (roadmap)

- [x] **Этап 0. База** — venv, agent-framework, OpenRouter, hello-world.
- [x] **Этап 1. Ядро** — Agent / Message / AgentSession, многоходовой диалог (`examples/01_core.py`).
- [x] **Этап 2. Инструменты** — `@tool`, function calling (`examples/02_tools.py`).
- [x] **Этап 3. Банда (Workflow)** — `SequentialBuilder`, developer → reviewer → tester (`examples/03_workflow.py`).
- [x] **Этап 4. Проект «Калькулятор»** — банда writer → developer → qa → committer, внутренний цикл developer↔qa (code-based), 77 тестов зелёные, коммит от committer + push (`examples/04_calculator.py`).
- [ ] **Этап 5. Продвинутое** — human-in-the-loop, checkpointing, memory.

## Текущая задача
Следующий шаг — **Этап 5**: human-in-the-loop, checkpointing, memory.

## Заметки
- Модель `baidu/ernie-5.5-flash-preview:free` работает хорошо (следует инструкциям,
  function calling ок), но часто rate limit (429) — подождать и повторить.
  `nvidia/nemotron-3-ultra-550b-a55b:free` — тоже free с tools, но хуже следует
  инструкциям.
- **Граф-цикл (WorkflowBuilder) на free-моделях НЕ работает** — они выдают tool_call
  текстом, AF останавливает. Цикл сделан code-based (детерминированный, масштабируемый).
- `load_dotenv(override=True)` обязателен: в системе висит старая
  `OPENROUTER_API_KEY`, которая иначе перебивает ключ из `.env`.
- `.env` в `.gitignore` (не коммитить ключ!). `git add -A` его не добавит.
- `SequentialBuilder(..., chain_only_agent_responses=True)` — передавать ответы по цепочке.
- `git_commit` — `--author=committer` + push (метка банды).