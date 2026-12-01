import logging
from llm import gerar_resposta

logging.basicConfig(level=logging.INFO)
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
        resultado = gerar_resposta(texto, SYSTEM_PROMPT)

        if not resultado or not resultado.strip():
            return "A IA não retornou uma resposta. Tente novamente."

        return resultado

    except Exception:
        logger.exception("Erro ao processar atividade com a LLM.")
        return "Não foi possível processar sua atividade. Tente novamente."