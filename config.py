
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

    try:
        max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1024"))
        temperature = float(os.getenv("LLM_TEMPERATURE", "0.2"))
        timeout = int(os.getenv("LLM_TIMEOUT", "300"))
    except ValueError as exc:
        raise ConfigError(
            "LLM_MAX_TOKENS, LLM_TEMPERATURE e LLM_TIMEOUT "
            "devem conter valores numéricos válidos."
        ) from exc

    if max_tokens <= 0:
        raise ConfigError("LLM_MAX_TOKENS deve ser maior que zero.")

    if not 0 <= temperature <= 2:
        raise ConfigError("LLM_TEMPERATURE deve estar entre 0 e 2.")

    if timeout <= 0:
        raise ConfigError("LLM_TIMEOUT deve ser maior que zero.")

    return {
        "base_url": base_url,
        "model": model,
        "api_key": api_key,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "timeout": timeout
    }
