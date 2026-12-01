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
- Gradio
- OpenAI Python SDK
- python-dotenv
- LLM institucional da capacitação Trends IA

## Organização dos arquivos

- `app.py`: interface da aplicação.
- `organizer.py`: lógica de organização das atividades e tratamento de erros.
- `llm.py`: comunicação com a LLM.
- `config.py`: carregamento e validação das configurações.
- `test_organizer.py`: testes automatizados da lógica da aplicação.
- `requirements.txt`: dependências do projeto.
- `.env.example`: modelo das variáveis de ambiente.
- `.gitignore`: arquivos e diretórios ignorados pelo Git.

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

Preencha as seguintes variáveis:

- `LLM_BASE_URL`: endereço da API da LLM.
- `LLM_MODEL`: identificação do modelo utilizado.
- `LLM_API_KEY`: chave de acesso à API.

As credenciais e configurações locais não devem ser publicadas no repositório.

**Observação:** o acesso à LLM institucional da capacitação depende do ambiente Devel disponibilizado pelo programa.

### 5. Executar a aplicação

```bash
python app.py
```

Acesse pelo navegador:

```