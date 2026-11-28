# Инструменты / handy-заметки (ветка `autogen`)

## Запуск (только Windows PowerShell)
```powershell
cd C:\Users\kaznachey\Desktop\develop\poorject
.venv\Scripts\python.exe main.py
```

## Кодировка (если битая кириллица в консоли)
```powershell
chcp 65001
$env:PYTHONIOENCODING='utf-8'
```

## Окружение
- Python: `.venv\Scripts\python.exe`
- Пакеты: `agent-framework`, `python-dotenv`
- Доустановить: `.venv\Scripts\python.exe -m pip install <пакет>`

## OpenRouter
- Клиент: `from agent_framework.openai import OpenAIChatCompletionClient`
  (chat completions — OpenRouter его поддерживает; `OpenAIChatClient` использует
  Responses API и даёт 401 на OpenRouter).
- `base_url="https://openrouter.ai/api/v1"`
- `api_key` из `OPENROUTER_API_KEY` (`.env`)
- `model` из `MODEL` (`.env`)
- `load_dotenv(override=True)` — обязательно (системная переменная перебивает `.env`).

## Полезное
- Документация: https://learn.microsoft.com/en-us/agent-framework/overview/
- Миграция с AutoGen: https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/
- Модели OpenRouter: https://openrouter.ai/models
- `.env` — единый для всех веток (в `.gitignore`).