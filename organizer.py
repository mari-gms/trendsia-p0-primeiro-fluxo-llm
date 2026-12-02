
import logging

from llm import (
    gerar_resposta,
    LLMConnectionError,
    LLMTimeoutError,
    LLMAuthenticationError,
    LLMServiceError,
)
from config import ConfigError


logging.basicConfig(level=logging.INFO)

logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpx2").setLevel(logging.WARNING)
logging.getLogger("openai").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """
Você é um assistente especializado em organizar atividades acadêmicas.

Sua tarefa é analisar enunciados de trabalhos, exercícios e projetos
e apresentar as informações de maneira clara e organizada.

Estruture sua resposta nas seguintes seções:

1. OBJETIVO
Explique o que o estudante precisa realizar.

2. REQUISITOS
Liste os itens obrigatórios que devem ser entregues.

3. PRAZO
Informe a data ou o prazo mencionado no enunciado.
Se não houver prazo informado, escreva "Não especificado".

4. ORIENTAÇÕES
Apresente regras, condições e observações importantes.

5. CHECKLIST
Crie uma lista de etapas sugeridas para ajudar o estudante
a concluir a atividade.

REGRAS IMPORTANTES:
- Não invente informações que não estejam no enunciado.
- Não transforme sugestões em exigências do professor.
- Diferencie claramente informações explícitas de sugestões.
- Utilize linguagem simples e objetiva.
- Preserve todos os detalhes importantes do enunciado.
"""


def organizar_atividade(texto):
    if not texto or not texto.strip():
        return "Por favor, insira o enunciado da atividade."

    try:
        logger.info("Iniciando processamento da atividade.")

        resultado = gerar_resposta(texto, SYSTEM_PROMPT)

        logger.info(
            "Processamento concluído. Tipo: %s. Resposta textual: %s.",
            type(resultado).__name__,
            isinstance(resultado, str) and bool(resultado.strip())
        )

        if not isinstance(resultado, str) or not resultado.strip():
            return "A IA não retornou uma resposta válida. Tente novamente."

        return resultado

    except ConfigError:
        logger.error("Erro nas configurações da aplicação.")
        return "Configurações inválidas ou ausentes. Verifique a configuração da aplicação."

    except LLMTimeoutError:
        logger.error("Tempo limite excedido na comunicação com a LLM.")
        return "A IA demorou demais para responder. Tente novamente."

    except LLMConnectionError:
        logger.error("Falha de conexão com a LLM.")
        return "Não foi possível conectar à IA. Verifique a disponibilidade do serviço."

    except LLMAuthenticationError:
        logger.error("Falha de autenticação com a LLM.")
        return "Não foi possível autenticar o acesso à IA."

    except LLMServiceError as exc:
        logger.error("Erro retornado pelo serviço da LLM: %s", exc)
        return "O serviço de IA apresentou um erro. Tente novamente mais tarde."

    except Exception as exc:
        logger.error(
            "Erro inesperado ao organizar atividade. Tipo: %s",
            type(exc).__name__
        )
        return "Ocorreu um erro inesperado. Tente novamente."
