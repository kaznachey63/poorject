# Карта проекта (ветка `autogen`)

## Файлы в корне
- `main.py` — hello-world на AutoGen через OpenRouter (точка входа).
- `.env` — модель + ключ (в `.gitignore`, не в git).
- `.gitignore` — что не коммитим (`.env`, `.venv`, кэши).
- `AGENTS.md` — правила работы (обращение, запуск, структура).
- `README.md` — общий обзор репо (с master).

## Папки
- `docs/` — заметки (этот файл, roadmap, tasks, tools).
- `examples/` — примеры по этапам roadmap (появляются по ходу).
- `.venv/` — окружение (autogen + openai + dotenv), в `.gitignore`.

## Как устроен hello-world (`main.py`)
1. `load_dotenv()` — грузит `.env` в переменные окружения.
2. `OpenAIChatCompletionClient(...)` — клиент к OpenRouter (модель + ключ + base_url + model_info).
3. `AssistantAgent(...)` — агент с этим клиентом.
4. `agent.run(task=...)` — запрос, ответ в `result.messages[-1].content`.

## Связи
- `roadmap.md` — что изучаем и в каком порядке.
- `tasks.md` — где мы сейчас (прогресс).
- `tools.md` — handy-команды и заметки.