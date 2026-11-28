# Tools: ништяки LangGraph (для Казначея)

Сюда Казначей говорит «занеси вот это», либо я (Донателло) сам добавляю найденные
полезные функции фреймворка. Чтобы держать в голове, чем LangGraph хорош.

## Ядро / граф
- `StateGraph` — типизированный граф состояния (`TypedDict` + reducers).
- `add_conditional_edges` — ветвление по состоянию (маршрутизация).
- `Annotated[..., add]` / `add_messages` — reducers: накопление, а не перезапись.
- `.compile()` → приложение; `.invoke()` / `.stream()` — запуск и стриминг.
- **Визуализация графа:** `app.get_graph().draw_mermaid()` — Mermaid-схема
  (вставить на https://mermaid.live); `draw_mermaid_png()` — PNG-картинка.

## Инструменты / агент
- `bind_tools` + `ToolNode` — модель сама зовёт инструменты (ReAct-цикл).
- `@tool` — функция → инструмент (схема выводится автоматически).

## Память / состояние
- `MemorySaver` (checkpointer) — состояние между вызовами.
- `thread_id` — раздельные сессии/диалоги.
- `get_state` / `update_state` — чтение и правка состояния вручную.

## Продвинутое
- `interrupt` — human-in-the-loop (pause/resume, approvals).
- `astream` / streaming по токенам и по узлам.
- Subgraphs — граф внутри графа.
- Time travel — откат к контрольной точке, ветвление истории.
- LangSmith — трассировка и отладка (опционально).

> Плейсхолдер: добавляй сюда фишки по мере прохождения roadmap.