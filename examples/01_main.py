r"""Этап 1. Hello-world на LangGraph через OpenRouter (точка входа).

Это ТОЧКА ВХОДА: только запуск + ввод от пользователя. Вся логика графа и
инструкции модели — в родном модуле `hello_graph.py` (подтягивается через import).

Так растём: один запускаемый файл, а внутри — свои файлы логики.
Дальше (этап 5-6) сюда добавятся импорты агентов и tools.

Запуск (только Windows PowerShell):
    .venv\Scripts\python.exe examples\01_main.py
"""

from hello_graph import build_graph


def main() -> None:
    app = build_graph()
    print("Спрашивай что угодно (или 'exit' для выхода):\n")
    while True:
        question = input("Ты: ").strip()
        if question.lower() in {"exit", "quit", "выход"}:
            print("Пока!")
            break
        if not question:
            continue
        result = app.invoke({"question": question})
        print(f"Бот: {result['answer']}\n")


if __name__ == "__main__":
    main()