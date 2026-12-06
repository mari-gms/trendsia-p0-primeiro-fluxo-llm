
import unittest
from unittest.mock import patch

from config import load_config, ConfigError


class TestLoadConfig(unittest.TestCase):

    def setUp(self):
        self.configuracoes_validas = {
            "LLM_BASE_URL": "https://exemplo.com/v1",
            "LLM_MODEL": "modelo-teste",
            "LLM_API_KEY": "chave-teste"
        }

    @patch("config.load_dotenv")
    def test_api_key_ausente(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes.pop("LLM_API_KEY")

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("LLM_API_KEY", str(contexto.exception))

    @patch("config.load_dotenv")
    def test_base_url_ausente(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes.pop("LLM_BASE_URL")

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("LLM_BASE_URL", str(contexto.exception))

    @patch("config.load_dotenv")
    def test_temperature_invalida(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes["LLM_TEMPERATURE"] = "valor-invalido"

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("valores numéricos válidos", str(contexto.exception))

    @patch("config.load_dotenv")
    def test_timeout_igual_a_zero(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes["LLM_TIMEOUT"] = "0"

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("LLM_TIMEOUT", str(contexto.exception))


    @patch("config.load_dotenv")
    def test_model_ausente(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes.pop("LLM_MODEL")

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("LLM_MODEL", str(contexto.exception))

    @patch("config.load_dotenv")
    def test_max_tokens_igual_a_zero(self, mock_load_dotenv):
        configuracoes = self.configuracoes_validas.copy()
        configuracoes["LLM_MAX_TOKENS"] = "0"

        with patch.dict("os.environ", configuracoes, clear=True):
            with self.assertRaises(ConfigError) as contexto:
                load_config()

        self.assertIn("LLM_MAX_TOKENS", str(contexto.exception))


if __name__ == "__main__":
    unittest.main()
