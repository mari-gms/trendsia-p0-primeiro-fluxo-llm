
import openai

from config import load_config


class LLMConnectionError(Exception):
    """Erro ao estabelecer conexão com a LLM."""
    pass


class LLMTimeoutError(Exception):
    """Tempo limite excedido na comunicação com a LLM."""
    pass


class LLMAuthenticationError(Exception):
    """Erro de autenticação na API da LLM."""
    pass


class LLMServiceError(Exception):
    """Erro retornado pelo serviço da LLM."""
    pass


def gerar_resposta(texto, system_prompt):
    try:
        config = load_config()

        client = openai.OpenAI(
            base_url=config["base_url"],
            api_key=config["api_key"],
            http_client=openai.DefaultHttpxClient(verify=False),
            timeout=config["timeout"],
        )

        response = client.chat.completions.create(
            model=config["model"],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": texto},
            ],
            max_tokens=config["max_tokens"],
            temperature=config["temperature"],
        )

        if not response.choices:
            raise LLMServiceError(
                "A LLM retornou uma resposta sem opções."
            )

        choice = response.choices[0]
        message = choice.message
        content = message.content

        if not content or not content.strip():
            extra = getattr(message, "model_extra", None) or {}

            raise LLMServiceError(
                "Resposta sem conteúdo textual. "
                f"finish_reason={choice.finish_reason}; "
                f"reasoning_content_present="
                f"{bool(extra.get('reasoning_content'))}"
            )

        return content

    except openai.APITimeoutError as exc:
        raise LLMTimeoutError(
            "O tempo limite da comunicação com a LLM foi excedido."
        ) from exc

    except openai.APIConnectionError as exc:
        raise LLMConnectionError(
            "Não foi possível estabelecer conexão com a LLM."
        ) from exc

    except openai.AuthenticationError as exc:
        raise LLMAuthenticationError(
            "Falha na autenticação com a LLM."
        ) from exc

    except openai.APIStatusError as exc:
        raise LLMServiceError(
            f"A LLM retornou um erro HTTP: {exc.status_code}."
        ) from exc

    except openai.OpenAIError as exc:
        raise LLMServiceError(
            "Ocorreu um erro durante a comunicação com a LLM."
        ) from exc
