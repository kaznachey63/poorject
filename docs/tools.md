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
- Пакеты: `autogen-agentchat`, `autogen-core`, `autogen-ext[openai]`, `python-dotenv`
- Доустановить: `.venv\Scripts\python.exe -m pip install <пакет>`

## OpenRouter
- Клиент: `from autogen_ext.models.openai import OpenAIChatCompletionClient`
- `base_url="https://openrouter.ai/api/v1"`
- `api_key` из `OPENROUTER_API_KEY` (`.env`)
- `model` из `MODEL` (`.env`)
- Для не-OpenAI моделей обязателен `model_info` (vision/function_calling/json_output/structured_output/family).

## Полезное
- Документация: https://microsoft.github.io/autogen/stable/
- Модели OpenRouter: https://openrouter.ai/models
- `.env` — единый для всех веток (в `.gitignore`).