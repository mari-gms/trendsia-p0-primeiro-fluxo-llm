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

### Por que utilizar uma LLM?

Os enunciados acadêmicos são escritos em linguagem natural e podem apresentar informações em diferentes estruturas e formatos. A utilização de uma LLM permite interpretar o contexto do texto e identificar objetivos, requisitos e orientações mesmo quando esses elementos não aparecem em uma estrutura padronizada.

Uma solução baseada exclusivamente em regras fixas teria maior dificuldade para lidar com a variedade de formas de escrita dos enunciados.

## Exemplo de utilização

**Entrada:**

```text
Desenvolva um programa em C que leia dois números inteiros e apresente a soma entre eles. O programa deverá solicitar os valores ao usuário e exibir o resultado na tela.
```

**Saída ilustrativa:**

```text
OBJETIVO
Desenvolver um programa em C que leia dois números inteiros e apresente a soma entre eles.

REQUISITOS
- Utilizar a linguagem C.
- Ler dois números inteiros informados pelo usuário.
- Calcular a soma dos valores.
- Exibir o resultado na tela.

PRAZO
Não especificado.

ORIENTAÇÕES
- Utilizar a entrada de dados para receber os números.
- Realizar a operação de adição.
- Apresentar o resultado ao usuário.

CHECKLIST
- Criar o arquivo do programa.
- Declarar as variáveis necessárias.
- Implementar a leitura dos números.
- Calcular a soma.
- Exibir o resultado.
- Compilar e testar o programa.
```

*O exemplo apresenta uma saída ilustrativa da organização esperada, não uma transcrição literal de uma execução específica.*

## Limites do projeto

O projeto possui escopo educacional e concentra-se na interpretação e organização de enunciados acadêmicos.

A aplicação:

- Não realiza as atividades acadêmicas pelo estudante.
- Não verifica automaticamente a correção das informações geradas pela LLM.
- Não cria eventos em calendários ou envia notificações.
- Não possui sistema de cadastro, autenticação de usuários ou banco de dados.
- Depende da disponibilidade e do acesso ao serviço de LLM utilizado.

As informações organizadas devem ser revisadas pelo estudante antes de serem utilizadas.

## Tecnologias utilizadas

- Python 3.12
- Gradio 6.32.0
- OpenAI Python SDK 3.60.0
- python-dotenv 1.2.4
- LLM institucional da capacitação Trends IA
- Docker

## Organização dos arquivos

- `app.py`: interface da aplicação.
- `organizer.py`: lógica de organização das atividades e tratamento de erros.
- `llm.py`: comunicação com a LLM.
- `config.py`: carregamento e validação das configurações.
- `test_organizer.py`: testes automatizados da lógica da aplicação.
- `test_llm.py`: teste automatizado da comunicação com a camada da LLM, utilizando mocks.
- `test_config.py`: testes automatizados de validação das configurações.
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
| `LLM_MAX_TOKENS` | Limite máximo de tokens da resposta. | `4096` |
| `LLM_TEMPERATURE` | Parâmetro de controle da geração de respostas. | `0.2` |
| `LLM_TIMEOUT` | Tempo limite da comunicação com a API, em segundos. | `300` |

As variáveis `LLM_BASE_URL`, `LLM_MODEL` e `LLM_API_KEY` são obrigatórias. As variáveis `LLM_MAX_TOKENS`, `LLM_TEMPERATURE` e `LLM_TIMEOUT` são opcionais e possuem valores padrão caso não sejam informadas.

As configurações de geração podem ser ajustadas por meio das variáveis de ambiente, sem necessidade de modificar o código-fonte.

O valor `anything` é apenas um exemplo de configuração utilizado no ambiente da capacitação, não uma credencial real. Caso o serviço exija uma chave específica, utilize a credencial fornecida pelo respectivo provedor.

As credenciais e configurações locais não devem ser publicadas no repositório.

**Observação sobre o ambiente:** o acesso à LLM institucional da capacitação depende do ambiente Devel disponibilizado pelo programa. A aplicação pode ser iniciada localmente, mas a comunicação com o servidor institucional depende da disponibilidade e do acesso à rede do ambiente autorizado.

### 5. Executar a aplicação

```bash
python app.py
```

Acesse pelo navegador:

```text
http://127.0.0.1:8080
```

## Testes automatizados

O projeto possui 18 testes automatizados desenvolvidos com `unittest` e `unittest.mock`.

Os testes verificam o comportamento da aplicação sem exigir chamadas reais à LLM.

Para executar todos os testes:

```bash
python -m unittest -v
```

Os testes estão distribuídos em três arquivos:

**`test_organizer.py` (11 testes):**

- Validação de entradas vazias ou contendo apenas espaços.
- Tratamento de erros de configuração.
- Tratamento de falhas de conexão e timeout.
- Tratamento de falhas de autenticação.
- Tratamento de erros retornados pelo serviço da LLM.
- Validação de respostas nulas, vazias ou contendo apenas espaços.
- Verificação do processamento de respostas válidas.

**`test_llm.py` (1 teste):**

- Verificação da criação do cliente e do envio dos parâmetros de configuração à API, incluindo modelo, mensagens, limite de tokens, temperatura e timeout.

**`test_config.py` (6 testes):**

- Identificação da ausência de `LLM_BASE_URL`.
- Identificação da ausência de `LLM_MODEL`.
- Identificação da ausência de `LLM_API_KEY`.
- Rejeição de valor não numérico para `LLM_TEMPERATURE`.
- Rejeição de `LLM_TIMEOUT` igual a zero.
- Rejeição de `LLM_MAX_TOKENS` igual a zero.

**Resultado da execução:** 18 testes executados com sucesso.

### Testes simulados e validação real

**Testes simulados:** os testes automatizados utilizam `unittest` e `unittest.mock` para verificar a lógica da aplicação e simular respostas e falhas na comunicação com a LLM. Esses testes não realizam chamadas reais ao modelo.

A função `load_config()` também realiza validações das configurações obrigatórias e dos parâmetros numéricos, identificando valores ausentes, vazios ou fora dos limites permitidos.

**Validação real:** a integração com a LLM institucional foi testada no ambiente Devel, por meio da interface da aplicação. Foi enviado um enunciado acadêmico e recebida uma resposta organizada nas seções previstas pelo projeto.

Também foi realizada uma validação em ambiente virtual limpo, com instalação das dependências, execução dos testes automatizados e inicialização da interface. Posteriormente, foram adicionados seis testes específicos para a configuração, totalizando 18 testes automatizados na versão atual.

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

Em outro teste, foram identificadas respostas incompletas da LLM, registradas nos logs com `finish_reason=length`. A investigação indicou que o limite de 1024 tokens era insuficiente para algumas respostas da aplicação. O valor de `LLM_MAX_TOKENS` foi aumentado para 4096 no ambiente Devel e, após a alteração, a aplicação conseguiu gerar a resposta corretamente.

O valor padrão também foi atualizado no `config.py` e no `.env.example`, mantendo a configuração consistente entre o código e o ambiente de execução.

Na configuração utilizada para o serviço institucional, a validação do certificado HTTPS foi desabilitada devido ao certificado apresentado pelo ambiente. Essa configuração é específica para a infraestrutura da capacitação e não é recomendada para aplicações em produção.

## Melhorias implementadas no P0 avançado

- Configurações da LLM externalizadas em variáveis de ambiente.
- Validação dos parâmetros de configuração.
- Modularização da comunicação com a LLM.
- Tratamento de diferentes categorias de erros.
- Implementação de logs para acompanhamento do processamento.
- Ampliação dos testes automatizados para 18 cenários, incluindo validações específicas das configurações.
- Ajuste do limite de tokens para melhorar a geração de respostas no ambiente Devel.
- Documentação das dependências e instruções de execução.
- Validação da aplicação em ambiente limpo e no ambiente Devel.

## Demonstração em vídeo

A apresentação do projeto, com demonstração do funcionamento da aplicação e explicação dos principais aspectos técnicos, está disponível no YouTube:

[Assistir à demonstração do Organizador de Atividades Acadêmicas](https://youtu.be/srr2VyHsUKo)

## Finalidade do projeto

Projeto desenvolvido para fins educacionais durante o Programa de Capacitação em Desenvolvimento de Agentes de IA da Trends IA.