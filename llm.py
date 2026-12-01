
import openai

from config import load_config


config = load_config()

client = openai.OpenAI(
    base_url=config["base_url"],
    api_key=config["api_key"],
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)


def gerar_resposta(texto, system_prompt):
    response = client.chat.completions.create(
        model=config["model"],
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": texto},
        ],
    )

    return response.choices[0].message.content
