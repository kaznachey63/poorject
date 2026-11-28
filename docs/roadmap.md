# Roadmap: Microsoft Agent Framework (от ядра к «банде» агентов)

Цель — освоить Microsoft Agent Framework (MAF, преемник AutoGen и Semantic Kernel)
так, чтобы ты мог **самостоятельно** собирать мультиагентные системы без подсказок.
Идём от простого к сложному, каждый этап = маленький рабочий пример в `examples/`.

> Модель и ключ — в `.env` (`MODEL`, `OPENROUTER_API_KEY`). Запуск — только
> из Windows PowerShell: `.venv\Scripts\python.exe <файл>.py`.

---

## Этап 0. База / окружение ✅ (сделано)
- venv + `agent-framework` + `python-dotenv`.
- OpenRouter через `OpenAIChatCompletionClient` (chat completions, не Responses).
- Hello-world (`main.py`) — агент отвечает.

## Этап 1. Ядро — фундамент
Понять базовые сущности MAF:
- `Agent` / `ChatAgent` — агент с инструкциями и клиентом.
- `ChatMessage` — единый тип сообщения (роли USER/ASSISTANT/TOOL/SYSTEM).
- `Thread` — состояние диалога (многоходовой разговор).
- **Результат:** понимаешь, как устроен агент и как держать контекст.

## Этап 2. Инструменты (`@tool`)
Дать агенту инструменты:
- Декоратор `@tool` — функция становится инструментом (схема выводится авто).
- Function calling — агент сам решает, когда вызвать инструмент.
- Hosted tools (code interpreter, web search) — обзор.
- **Результат:** умеешь давать агенту инструменты.

## Этап 3. Банда агентов (Workflow)
То, ради чего MAF создавался — несколько агентов:
- `Workflow` — граф-based оркестрация (типизированный граф, рёбра, executor'ы).
- Оркестрации: sequential, parallel, magentic.
- Роли: `developer`, `reviewer`, `tester` (как в crewai).
- **Результат:** собираешь «банду» из нескольких агентов.

## Этап 4. Проект «Калькулятор» (перенос примера из crewai)
Повторяем то, что было в crewai, но на MAF — чтобы сравнить подходы:
- Банда: `python-developer` пишет калькулятор, `qa-engineer` пишет/гоняет тесты,
  `git-committer` коммитит.
- Инструменты: `run_pytest`, `git_commit` (как в crewai `tools/`).
- **Результат:** тот же калькулятор, но на MAF. Сравнение с crewai.

## Этап 5. Продвинутое (крепкая база)
- Human-in-the-loop (approvals, pause/resume).
- Checkpointing / state (долгоживущие процессы).
- Memory / thread persistence.
- **Результат:** самостоятельная работа, уверенное чтение документации.

---

## Как заниматься по этому roadmap
1. Читаешь этап → я делаю минимальный пример в `examples/`.
2. Ты запускаешь, ломаешь, меняешь — разбираешься.
3. Отмечаешь прогресс в `docs/tasks.md`.
4. Переходишь к следующему этапу.

> Документация: https://learn.microsoft.com/en-us/agent-framework/overview/
> Миграция с AutoGen: https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/