import os

import gradio as gr
import openai
from dotenv import load_dotenv


load_dotenv()

client = openai.OpenAI(
    base_url=os.getenv("LLM_BASE_URL"),
    api_key=os.getenv("LLM_API_KEY"),
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)

MODEL = os.getenv("LLM_MODEL")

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
    if not texto.strip():
        return "Por favor, insira o enunciado da atividade."

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": texto},
            ],
        )

        resultado = response.choices[0].message.content

        if not resultado:
            return "A IA não retornou uma resposta. Tente novamente."

        return resultado

    except Exception as erro:
        print(f"Erro na comunicação com a LLM: {erro}")
        return "Não foi possível processar sua atividade. Tente novamente."


interface = gr.Interface(
    fn=organizar_atividade,
    inputs=gr.Textbox(
        label="Enunciado da atividade",
        placeholder="Cole aqui as instruções da sua atividade acadêmica...",
        lines=8
    ),
    outputs=gr.Markdown(label="Atividade organizada"),
    title="Organizador de Atividades Acadêmicas",
    description=(
        "Transforme instruções acadêmicas em informações "
        "organizadas e um checklist."
    )
)


if __name__ == "__main__":
    interface.launch(
        server_name="0.0.0.0",
        server_port=8080
    )
