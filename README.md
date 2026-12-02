# Organizador de Atividades Acadêmicas

Projeto desenvolvido durante o Programa de Capacitação em Desenvolvimento de Agentes de IA da Trends IA, como parte do desafio P0: Primeiro Fluxo com LLM.

## Sobre o projeto

O Organizador de Atividades Acadêmicas é uma aplicação desenvolvida em Python que utiliza um Modelo de Linguagem de Grande Escala (LLM) para analisar enunciados de trabalhos, exercícios e projetos acadêmicos.

A aplicação transforma instruções textuais em informações organizadas, facilitando a compreensão do que precisa ser realizado pelo estudante.

## Problema

Enunciados acadêmicos podem apresentar objetivos, requisitos, prazos e orientações distribuídos em textos extensos. Isso pode dificultar a identificação das tarefas e dos critérios necessários para concluir uma atividade.

## Público-alvo

Estudantes que desejam compreender melhor as instruções de trabalhos, exercícios e projetos acadêmicos.

## Solução

A aplicação recebe o enunciado de uma atividade e utiliza uma LLM para organizar as informações nas seguintes seções:

- **Objetivo:** o que precisa ser realizado.
- **Requisitos:** itens que devem ser entregues.
- **Prazo:** data ou período informado no enunciado.
- **Orientações:** regras e condições importantes.
- **Checklist:** etapas sugeridas para auxiliar na realização da atividade.

A aplicação busca diferenciar informações explicitamente presentes no enunciado de sugestões geradas pela IA. Quando não existe prazo informado, deve indicar que ele não foi especificado.

## Tecnologias utilizadas

- Python 3.12
- Gradio 6.32.0
- OpenAI Python SDK 3.60.0
- python-dotenv 1.2.4
- LLM institucional da capacitação Trends IA

## Organização dos arquivos

- `app.py`: interface da aplicação.
- `organizer.py`: lógica de organização das atividades e tratamento de erros.
- `llm.py`: comunicação com a LLM.
- `config.py`: carregamento e validação das configurações.
- `test_organizer.py`: testes automatizados da lógica da aplicação.
- `test_llm.py`: testes automatizados da integração com a camada de comunicação, utilizando mocks.
- `requirements.txt`: dependências do projeto.
- `.env.example`: modelo das variáveis de ambiente.
- `.gitignore`: arquivos e diretórios ignorados pelo Git.
- `Dockerfile`: instruções para construção da imagem da aplicação.

## Configuração e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/mari-gms/trendsia-p0-primeiro-fluxo-llm.git
cd trendsia-p0-primeiro-fluxo-llm
```

### 2. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativar no Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando `.env.example` como referência.

Configure as seguintes variáveis:

| Variável | Descrição | Exemplo de configuração |
|---|---|---|
| `LLM_BASE_URL` | Endereço da API da LLM. | `https://llm-internal.softex:9001/v1` |
| `LLM_MODEL` | Identificação do modelo utilizado. | `qwen3.5:9b-q4_K_M` |
| `LLM_API_KEY` | Chave de acesso à API. | `anything` |
| `LLM_MAX_TOKENS` | Limite máximo de tokens da resposta. | `1024` |
| `LLM_TEMPERATURE` | Parâmetro de controle da geração de respostas. | `0.2` |
| `LLM_TIMEOUT` | Tempo limite da comunicação com a API, em segundos. | `300` |

LLM_BASE_URL, LLM_MODEL e LLM_API_KEY são obrigatórias. As variáveis LLM_MAX_TOKENS, LLM_TEMPERATURE e LLM_TIMEOUT são opcionais e possuem valores padrão caso não sejam informadas.

As configurações de geração possuem valores padrão e podem ser ajustadas por meio das variáveis de ambiente, sem necessidade de modificar o código-fonte.

As credenciais e configurações locais não devem ser publicadas no repositório.

**Observação:** o acesso à LLM institucional da capacitação depende do ambiente Devel disponibilizado pelo programa. A aplicação pode ser iniciada localmente, mas a comunicação com o servidor institucional depende da disponibilidade e do acesso à rede do ambiente autorizado.

### 5. Executar a aplicação

```bash
python app.py
```

Acesse pelo navegador:

```text
http://127.0.0.1:8080
```

## Testes automatizados

O projeto possui testes automatizados desenvolvidos com `unittest` e `unittest.mock`.

Os testes verificam o comportamento da aplicação sem exigir chamadas reais à LLM.

Para executar todos os testes:

```bash
python -m unittest -v
```

Os testes contemplam:

- Validação de entradas vazias ou contendo apenas espaços.
- Tratamento de erros de configuração.
- Tratamento de falhas de conexão e timeout.
- Tratamento de falhas de autenticação.
- Tratamento de erros retornados pelo serviço da LLM.
- Validação de respostas vazias ou inválidas.
- Verificação do processamento de respostas válidas.
- Verificação do envio dos parâmetros de configuração à API.

**Resultado dos testes:** 12 testes automatizados executados com sucesso.

## Tratamento de erros e logs

A aplicação possui tratamento de erros para diferentes situações que podem ocorrer durante a execução, incluindo problemas de configuração, conexão, autenticação, timeout e falhas no serviço da LLM.

Também utiliza registros de log para acompanhar o processamento e facilitar a identificação de problemas.

Os logs evitam registrar enunciados completos, respostas da LLM, chaves de API ou outras informações sensíveis.

## Implantação e validação

A aplicação foi empacotada utilizando Docker e executada no ambiente Devel disponibilizado pela capacitação Trends IA.

A validação no ambiente incluiu:

- Inicialização da aplicação e disponibilização da interface Gradio.
- Verificação do acesso à LLM institucional.
- Testes com enunciados acadêmicos.
- Verificação da organização das respostas.
- Verificação do tratamento de entradas vazias.

Durante os testes, foram observadas falhas de timeout no histórico de execução do ambiente Devel. A investigação por meio de logs permitiu identificar que a aplicação conseguia receber respostas textuais válidas da LLM, mesmo quando o histórico apresentava falha de conexão. O acesso direto à interface pública permitiu concluir uma execução com sucesso.

## Melhorias implementadas no P0 avançado

- Configurações da LLM externalizadas em variáveis de ambiente.
- Validação dos parâmetros de configuração.
- Modularização da comunicação com a LLM.
- Tratamento de diferentes categorias de erros.
- Implementação de logs para acompanhamento do processamento.
- Testes automatizados com simulação de respostas e falhas.
- Documentação das dependências e instruções de execução.
- Validação da aplicação no ambiente Devel.

## Licença

Projeto desenvolvido para fins educacionais durante o Programa de Capacitação em Desenvolvimento de Agentes de IA da Trends IA.