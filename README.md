# poorject

A crewAI project using JSON-first configuration.

## Running

```bash
crewai run
```

## Project Structure

- `agents/` - Agent definitions (JSONC)
- `crew.jsonc` - Crew definition with tasks and configuration
- `tools/` - Custom tools (Python)
- `knowledge/` - Knowledge files for agents

> **Note:** `custom:<name>` tool references execute `tools/<name>.py` as local
> Python code when the crew loads. Only run crew projects from sources you
> trust.

## 🗺️ Project Map — карта проекта poorject

> Разбор всего пространства проекта: кто, к чему относится и зачем нужен.
> Составлено Донателло для Казначея. 🐢

### 📁 Папки

| Папка | Кому/чему принадлежит | Что внутри | Назначение |
|---|---|---|---|
| **`agents/`** | 🧑‍💼 Ребята (crew) | `technical-writer.jsonc`, `python-developer.jsonc`, `auto-qa-engineer.jsonc` | «Личные дела» агентов: роль, цель, бэкстори, модель, инструменты |
| **`tools/`** | 🛠️ Инструменты (для ребят) | пусто | Кастомные Python-инструменты (`custom:<name>` → `tools/<name>.py`), которые агенты могут вызывать |
| **`knowledge/`** | 📚 База знаний (для ребят) | `user_preference.txt` (заглушка) | Файлы со знаниями, которые подгружаются в контекст агентов (pref-файлы, доки, факты) |
| **`skills/`** | 🎓 Навыки (для ребят) | `.gitkeep` (пусто) | Скиллы crewAI — переиспользуемые инструкции/процедуры, подключаются к агентам через `skills:` |

### 📄 Файлы

| Файл | Кому/чему принадлежит | Назначение |
|---|---|---|
| **`crew.jsonc`** | 🧠 Ядро crew | Главный конфиг: список агентов, задачи (`tz_task`→`code_task`→`test_task`), процесс `sequential`, модель менеджера, `memory`, `inputs` |
| **`agents/*.jsonc`** | 🧑‍💼 Каждый агент | Конфиги конкретных агентов (см. папку `agents/` выше) |
| **`eval.jsonc`** | ✅ Процесс оценки | Критерии «что значит хорошо»: `criteria`, `assertions`. ⚠️ Пока дефолтная заглушка, не под наш калькулятор |
| **`pyproject.toml`** | 📦 Проект / `uv` | Метаданные пакета, зависимости (`crewai[tools]`), Python-версия, `[tool.crewai]` → `type=crew`, `definition=crew.jsonc`, `project_id` |
| **`uv.lock`** | 🔒 `uv` | Зафиксированные версии зависимостей (должен быть в git — для воспроизводимости) |
| **`.env`** | 🔑 Секреты (локально) | `MODEL` + `OPENROUTER_API_KEY`. В git НЕ попадает (в `.gitignore`), при деплое загружается в AMP |
| **`.gitignore`** | 🧹 Git | Что не коммитить: `.env`, `__pycache__/`, `.DS_Store`, `report.md`, `.crewai/` |
| **`README.md`** | 👋 Документация | Краткое описание проекта и как запускать (`crewai run`) |
| **`AGENTS.md`** | 🤖 **Для меня, Донателло** | Мой устав: как работать в проекте (pull, login, eval, deploy, что можно сам, где спросить тебя) |
| **`CLAUDE.md`** | 🤖 Для Claude Code | Импортирует `@AGENTS.md` (общий устав) + место для Claude-специфичных заметок |
| **`CURSOR.md`** | 🤖 Для Cursor | Импортирует `@AGENTS.md` + место для Cursor-специфичных заметок |
| **`GEMINI.md`** | 🤖 Для Gemini CLI | Импортирует `@./AGENTS.md` + место для Gemini-специфичных заметок |

### 🗺️ Как это всё связано (в двух словах)

```
crew.jsonc  ──читает──►  agents/*.jsonc   (кто ребята)
     │                          │
     └──► запускает по задачам ┘
                │
                ▼
     ребята могут тянуть:  tools/  +  knowledge/  +  skills/

AGENTS.md ──управляет──►  МЕНЯ (Донателло), а я по нему настраиваю crew
```
