# Карта проекта (ветка `autogen`)

## Файлы в корне
- `main.py` — hello-world на Microsoft Agent Framework через OpenRouter (точка входа).
- `.env` — модель + ключ (в `.gitignore`, не в git).
- `.gitignore` — что не коммитим (`.env`, `.venv`, кэши).
- `AGENTS.md` — правила работы (обращение, запуск, структура).
- `README.md` — общий обзор репо (с master).

## Папки
- `docs/` — заметки (этот файл, roadmap, tasks, tools).
- `examples/` — примеры по этапам roadmap (появляются по ходу).
- `.venv/` — окружение (agent-framework + dotenv), в `.gitignore`.

## Как устроен hello-world (`main.py`)
1. `load_dotenv(override=True)` — грузит `.env` (перебивая системные переменные).
2. `OpenAIChatCompletionClient(...)` — клиент к OpenRouter (модель + ключ + base_url).
3. `Agent(name=..., client=..., instructions=...)` — агент с инструкциями.
4. `await agent.run("...")` — запрос, ответ печатается.

## Связи
- `roadmap.md` — что изучаем и в каком порядке.
- `tasks.md` — где мы сейчас (прогресс).
- `tools.md` — handy-команды и заметки.