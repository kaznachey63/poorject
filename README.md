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
- `calculator/` - Pilot output (code + tests)
- `docs/` - Docs (ROADMAP, project map, notes)

> **Note:** `custom:<name>` tool references execute `tools/<name>.py` as local
> Python code when the crew loads. Only run crew projects from sources you
> trust.

## 🗺️ Project Map

Полная карта проекта — в [`docs/projectmap.md`](docs/projectmap.md).