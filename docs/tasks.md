# 📋 Tasks — ждут решения (для Донателло)

> Задачи и развилки, по которым нужно будет принять решение. Ведёт Донателло. 🐢

## Ждут решения

- **Механика цикла / Flow** (ROADMAP п.1) — петля «код → QA → фикс → снова QA»
  не работает в `sequential`. Вернуться, когда будем готовы к `Flow`/`hierarchical`.
- **Knowledge + эмбеддер (эксперимент).** Создан уникальный файл
  `knowledge/calc_edge_cases.md`, привязан к `python-developer` через
  `tools/knowledge_sources.py` + OpenRouter-эмбеддер. Проверить на реальном
  `crewai run`, что знание подгружается в контекст.

## Заметки

- **venv — только из Windows/PowerShell, не из WSL** (WSL-uv ломает `.venv`).
- **Knowledge/эмбеддер:** `knowledge_sources` в JSON — это `{"python": "module.attr"}`,
  где attr — готовый экземпляр `TextFileKnowledgeSource` (см. `knowledge_sources.py` в корне).
  Путь передавать как `Path` (иначе crewai префиксует `knowledge/` ещё раз). Эмбеддер —
  **только free**: `nvidia/nemotron-3.5-embed-1b:free` (OpenRouter, prompt=0). Проверено.
- **Правило коммита:** нет открытых дискуссий → коммичу молча; есть → жду подтверждения.
- **Free-модель nemotron слаба:** на одном прогоне записала прозу вместо кода, а `output_file`
  затёр файл. Убрали `output_file` (пишем только через `FileWriterTool`) + усилили инструкции/guardrail.