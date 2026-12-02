
import unittest
from unittest.mock import patch, MagicMock

from llm import gerar_resposta


class TestGerarResposta(unittest.TestCase):

    @patch("llm.openai.DefaultHttpxClient")
    @patch("llm.openai.OpenAI")
    @patch("llm.load_config")
    def test_envio_dos_parametros(
        self,
        mock_load_config,
        mock_openai,
        mock_http_client
    ):
        mock_load_config.return_value = {
            "base_url": "https://exemplo.com/v1",
            "model": "modelo-teste",
            "api_key": "chave-teste",
            "max_tokens": 1024,
            "temperature": 0.2,
            "timeout": 300
        }

        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Resposta simulada"

        mock_client = mock_openai.return_value
        mock_client.chat.completions.create.return_value = mock_response

        resultado = gerar_resposta(
            "Enunciado de teste",
            "Prompt de sistema"
        )

        self.assertEqual(resultado, "Resposta simulada")

        mock_openai.assert_called_once_with(
            base_url="https://exemplo.com/v1",
            api_key="chave-teste",
            http_client=mock_http_client.return_value,
            timeout=300
        )

        mock_client.chat.completions.create.assert_called_once_with(
            model="modelo-teste",
            messages=[
                {"role": "system", "content": "Prompt de sistema"},
                {"role": "user", "content": "Enunciado de teste"}
            ],
            max_tokens=1024,
            temperature=0.2
        )


if __name__ == "__main__":
    unittest.main()
