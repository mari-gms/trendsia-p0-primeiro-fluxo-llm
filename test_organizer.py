
import unittest
from unittest.mock import patch

from organizer import organizar_atividade
from config import ConfigError
from llm import (
    LLMConnectionError,
    LLMTimeoutError,
    LLMAuthenticationError,
    LLMServiceError,
)


class TestOrganizarAtividade(unittest.TestCase):

    def test_entrada_vazia(self):
        resultado = organizar_atividade("")
        self.assertEqual(
            resultado,
            "Por favor, insira o enunciado da atividade."
        )

    def test_entrada_com_espacos(self):
        resultado = organizar_atividade("   ")
        self.assertEqual(
            resultado,
            "Por favor, insira o enunciado da atividade."
        )

    @patch("organizer.gerar_resposta", side_effect=ConfigError("Configuração ausente"))
    def test_configuracao_invalida(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "Configurações inválidas ou ausentes. Verifique a configuração da aplicação."
        )

    @patch("organizer.gerar_resposta", side_effect=LLMConnectionError("Falha simulada"))
    def test_falha_de_conexao(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "Não foi possível conectar à IA. Verifique a disponibilidade do serviço."
        )

    @patch("organizer.gerar_resposta", side_effect=LLMTimeoutError("Timeout simulado"))
    def test_timeout(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "A IA demorou demais para responder. Tente novamente."
        )

    @patch("organizer.gerar_resposta", side_effect=LLMAuthenticationError("Autenticação simulada"))
    def test_falha_de_autenticacao(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "Não foi possível autenticar o acesso à IA."
        )

    @patch("organizer.gerar_resposta", side_effect=LLMServiceError("Erro simulado"))
    def test_erro_do_servico(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "O serviço de IA apresentou um erro. Tente novamente mais tarde."
        )

    @patch("organizer.gerar_resposta", return_value=None)
    def test_resposta_none(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "A IA não retornou uma resposta válida. Tente novamente."
        )

    @patch("organizer.gerar_resposta", return_value="")
    def test_resposta_vazia(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "A IA não retornou uma resposta válida. Tente novamente."
        )

    @patch("organizer.gerar_resposta", return_value="   ")
    def test_resposta_com_espacos(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "A IA não retornou uma resposta válida. Tente novamente."
        )

    @patch("organizer.gerar_resposta", return_value="Atividade organizada com sucesso.")
    def test_resposta_valida(self, mock_gerar):
        resultado = organizar_atividade("Teste de atividade")
        self.assertEqual(
            resultado,
            "Atividade organizada com sucesso."
        )


if __name__ == "__main__":
    unittest.main()
