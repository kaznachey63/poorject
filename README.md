# poorject

A crewAI project using JSON-first configuration.

## Running

```bash
crewai run                 # запускает Flow (src/poorject/main.py)
crewai flow plot           # визуализация графа
# или напрямую:
python src/poorject/main.py
```

## Project Structure

- `src/poorject/` - Flow по уставу (`main.py`, entrypoint `kickoff()`), обёртка над crew
- `agents/` - Agent definitions (JSONC)
- `crew.jsonc` - Crew definition with tasks and configuration
- `tools/` - Custom tools (Python)
- `knowledge/` - Knowledge files for agents
- `calculator/` - Pilot output (code + tests), генерится в корне
- `docs/` - Docs (project map, tasks, tools)

> **Note:** `custom:<name>` tool references execute `tools/<name>.py` as local
> Python code when the crew loads. Only run crew projects from sources you
> trust.

## 🗺️ Project Map

Полная карта проекта — в [`docs/projectmap.md`](docs/projectmap.md).