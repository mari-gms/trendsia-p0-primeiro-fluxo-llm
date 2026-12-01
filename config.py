
import os
from dotenv import load_dotenv


class ConfigError(Exception):
    """Erro relacionado às configurações da aplicação."""
    pass


def load_config():
    load_dotenv()

    base_url = os.getenv("LLM_BASE_URL", "").strip()
    model = os.getenv("LLM_MODEL", "").strip()
    api_key = os.getenv("LLM_API_KEY", "").strip()

    missing = []

    if not base_url:
        missing.append("LLM_BASE_URL")

    if not model:
        missing.append("LLM_MODEL")

    if not api_key:
        missing.append("LLM_API_KEY")

    if missing:
        raise ConfigError(
            "Configurações ausentes ou vazias: "
            + ", ".join(missing)
        )

    return {
        "base_url": base_url,
        "model": model,
        "api_key": api_key
    }
