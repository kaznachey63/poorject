r"""Единая точка настройки LLM (провайдер / ключ / base_url).

Все примеры (01, 02, 03...) берут модель ТОЛЬКО отсюда:
    from llm import make_llm
    llm = make_llm()

Меняешь провайдера/ключ в одном месте — в `.env` — а файлы не трогаешь.

Выбор провайдера — флаг `LLM_PROVIDER` в `.env`:
    LLM_PROVIDER=groq         # Groq
    LLM_PROVIDER=openrouter   # OpenRouter

Если флаг не задан — авто-определение по тому, какой ключ есть в `.env`
(приоритет: groq, потом openrouter).

Модель — `MODEL` в `.env`. Можно переопределить под провайдера:
`MODEL_GROQ` / `MODEL_OPENROUTER` (если заданы — важнее общего `MODEL`).
"""

import os
import sys

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

# Русская консоль Windows (cp1251) не умеет печатать некоторые символы из ответов
# модели (например, узкий неразрывный пробел \u202f). Заменяем непечатаемые
# символы на '?', чтобы вывод не падал с UnicodeEncodeError.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")


# Реестр провайдеров: имя -> (base_url, имя переменной с ключом, переменная модели).
PROVIDERS = {
    "groq": (
        "https://api.groq.com/openai/v1",
        "GROQ_API_KEY",
        "MODEL_GROQ",
    ),
    "openrouter": (
        "https://openrouter.ai/api/v1",
        "OPENROUTER_API_KEY",
        "MODEL_OPENROUTER",
    ),
}


def _pick_provider() -> str:
    """Выбирает провайдера: по флагу LLM_PROVIDER, иначе авто по наличию ключа."""
    flag = os.environ.get("LLM_PROVIDER", "").strip().lower()
    if flag:
        if flag not in PROVIDERS:
            raise ValueError(
                f"LLM_PROVIDER='{flag}' неизвестен. Доступно: {', '.join(PROVIDERS)}"
            )
        return flag
    # Авто: первый провайдер, у которого есть ключ.
    for name, (_, key_env, _) in PROVIDERS.items():
        if os.environ.get(key_env):
            return name
    raise ValueError(
        "Не найден ни один ключ. Задай GROQ_API_KEY или OPENROUTER_API_KEY в .env"
    )


def make_llm() -> ChatOpenAI:
    """Собирает ChatOpenAI под выбранного провайдера из `.env`."""
    provider = _pick_provider()
    base_url, key_env, model_env = PROVIDERS[provider]

    api_key = os.environ.get(key_env)
    if not api_key:
        raise ValueError(f"Провайдер '{provider}', но {key_env} не задан в .env")

    model = os.environ.get(model_env) or os.environ["MODEL"]

    return ChatOpenAI(model=model, api_key=api_key, base_url=base_url)


if __name__ == "__main__":
    # Быстрая проверка: какой провайдер/модель выбраны и живой ли ответ.
    provider = _pick_provider()
    print(f"provider = {provider}")
    print(f"model    = {os.environ.get(PROVIDERS[provider][2]) or os.environ['MODEL']}")
    print("answer   =", make_llm().invoke("Ответь одним словом: работает?").content)