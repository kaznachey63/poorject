"""Готовые экземпляры источников знаний для JSON-crew.

Ссылка в agents/*.jsonc: {"python": "knowledge_sources.calc_edge_cases"}

Почему обёртка: JSON-загрузчик crewAI принимает в `knowledge_sources` только
объект-экземпляр (строку-путь он отвергает). Поэтому путь к файлу знаний
заворачивается в готовый экземпляр TextFileKnowledgeSource здесь.
"""

from pathlib import Path

from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource

# Детальный справочник по edge-cases калькулятора (уникальные данные).
# Path (не строка) — чтобы crewai не префиксовал путь ещё раз.
calc_edge_cases = TextFileKnowledgeSource(
    file_paths=[Path("knowledge/calc_edge_cases.md")],
)