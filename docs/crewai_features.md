# 🚀 CrewAI — фишки, которые ещё не прошли (базовые + продвинутые)

> Что мы **не** трогали в пилоте-калькуляторе. Составил Донателло для Казначея. 🐢
> Официальные доки: https://docs.crewai.com/en/concepts/<feature>

## Базовые (ещё не трогали)

1. **Structured output** — `Task(output_pydantic=Model)` / `output_json=Model`; результат в `result.pydantic` / `.json_dict` (мы использовали только `.raw`).
2. **Async и batch** — `await crew.akickoff(...)`, `kickoff_for_each(inputs=[...])` (один crew на много входов), `akickoff_for_each`.
3. **Memory (базово)** — `Crew(memory=True)` для crew; в Flow — `self.remember()` / `self.recall()`.
4. **Files** — `kickoff(input_files={"chart": ImageFile(source="chart.png")})` (`from crewai_files import ImageFile`).

## Продвинутые фишки (по пунктам)

1. **Flow Persistence (`@persist`)** — сохранять состояние Flow между запусками (SQLite по умолчанию). Продолжить прогон: `kickoff(inputs={"id": ...})`; форк: `kickoff(restore_from_state_id=...)`.
2. **Artifacts** — файлы, которые люди смотрят/шаривают: `Task(artifact=Artifact(identifier="report", title="Report", kind="html"))`; в Flow — `save_artifact(...)`.
3. **Human-in-the-loop** — `@human_feedback(message=..., emit=["approved","rejected"], llm=...)` — пауза Flow на оценку человека, маршрутизация по ответу.
4. **Hierarchical crews** — `Crew(process=Process.hierarchical, manager_llm=...)` или `manager_agent=`; делегирование `Agent(allow_delegation=True)`.
5. **Planning** — `Agent(planning_config=PlanningConfig(...))` (планирует и перепланирует); `Crew(planning=True)` — план на все задачи.
6. **Streaming** — `stream=True` у crew/flow; итерировать `kickoff()`, затем `.result`.
7. **Events** — `BaseEventListener` + `@crewai_event_bus.on(Event)` в `setup_listeners` (свои обработчики событий).
8. **Hooks** — `@on(InterceptionPoint.PRE_TOOL_CALL)` (и `POST_TOOL_CALL`, `PRE_MODEL_CALL`, `POST_MODEL_CALL`); `HookAborted` — блокировать. Kickoff-хуки: `@before_kickoff` / `@after_kickoff` в `@CrewBase`.
9. **MCP** — `Agent(mcps=["https://.../mcp", "<slug>", MCPServerStdio(...)])` — подключение внешних MCP-серверов как инструментов.
10. **A2A (agent-to-agent)** — `Agent(a2a=A2AClientConfig(endpoint=...))` зовёт удалённого агента; `A2AServerConfig` — выставляет своего.
11. **Chat / conversational flows** — `crewai chat` (разговор с crew); Flow с `conversational = True`; `flow.handle_turn(msg, session_id=...)`.
12. **Checkpoints** — `Crew(checkpoint=True)`; продолжить с `kickoff(from_checkpoint=CheckpointConfig(restore_from=path))`.
13. **Guardrails (продвинуто)** — `guardrails=[...]` (несколько), `fn(output) -> (True, value) | (False, feedback)`.
14. **Custom LLM / LiteLLM / Responses API** — `LLM(model="groq/...")` через LiteLLM; OpenAI Responses: `LLM(model="openai/...", api="responses")`.
15. **Flow conditions** — `@listen(or_(a, b))`, `and_(a, b)`; сложные `@router` с `-> Literal[...]` / `emit=[...]`.
16. **AMP Skills** — переиспользуемые инструкции команды: `crewai skill search`, подключение `skills: ["@<org>/<handle>@<version>"]`, `skills=load_skills([...])`.
17. **AMP Integrations** — `apps: [slack/send_message]` / `CrewaiPlatformTools(apps=[...])` — Gmail, Slack, HubSpot, Jira, Notion, GitHub и др. без ручных API-клиентов.
18. **Deploy / Triggers / Schedules** — база уже трогали (`deploy create/push`, `/kickoff`); продвинуто — расписания AMP, триггеры приложений, GitHub-интеграция, CI-редеплой.

## Как читать дальше
Каждый пункт — отдельная страница `docs.crewai.com/en/concepts/<feature>` (или `learn/...`). Для Orcabulary пригодятся: **#1 @persist**, **#2 artifacts**, **#3 human_feedback**, **#17 integrations**, **#18 deploy/schedules**.