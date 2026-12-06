# Relatório de Execução
## Organizador de Atividades Acadêmicas

**Projeto:** Programa de Capacitação em Desenvolvimento de Agentes de IA – Trends IA

**Etapa:** P0 – Primeiro fluxo com LLM

**Desenvolvedora:** Mariana da Silva Gomes

## 1. Evolução do projeto

O projeto foi desenvolvido com o objetivo de facilitar a interpretação e a organização de enunciados de atividades acadêmicas, utilizando uma aplicação Python integrada a um Modelo de Linguagem de Grande Escala (LLM).

O desenvolvimento foi realizado de forma incremental, passando por três etapas:

### 1.1. Etapa básica

Inicialmente, foi construída uma aplicação simples utilizando Python e Gradio. A interface permite que o estudante insira o enunciado de uma atividade e receba uma resposta organizada pela LLM.

Nessa etapa, foi implementado o fluxo principal de entrada de texto, comunicação com o modelo e apresentação da resposta.

### 1.2. Etapa intermediária

Na etapa intermediária, o código foi reorganizado em módulos com responsabilidades distintas:

- `app.py`: interface gráfica da aplicação.
- `organizer.py`: validação da entrada, organização da atividade e tratamento de erros.
- `llm.py`: comunicação com a LLM institucional.
- `config.py`: leitura e validação das configurações necessárias.

Também foram adicionados mecanismos de tratamento de exceções, registros de execução (logs) e testes automatizados, tornando a aplicação mais organizada e preparada para lidar com falhas.

### 1.3. Etapa avançada

Na etapa avançada, foram implementadas melhorias para permitir a configuração dos parâmetros de comunicação e geração da LLM sem necessidade de modificar o código principal.

Foram adicionadas validações para os parâmetros numéricos, ampliação dos testes automatizados, documentação das configurações e orientações para execução do projeto.

O resultado foi uma aplicação modular, configurável e com mecanismos de validação e tratamento de erros.

## 2. Decisões técnicas

### 2.1. Utilização de Python e Gradio

Python foi escolhido pela simplicidade e pela disponibilidade de bibliotecas para integração com modelos de linguagem. O Gradio foi utilizado para construir uma interface web simples, sem a necessidade de desenvolver um front-end separado.

Uma alternativa seria criar uma interface utilizando HTML, CSS e JavaScript, mas isso aumentaria o escopo inicial do projeto. Para os objetivos do P0, o Gradio permitiu concentrar os esforços na integração com a LLM.

### 2.2. Integração com a LLM institucional por meio do SDK da OpenAI

Foi utilizado o endpoint institucional disponibilizado pelo programa Trends IA, por meio de uma API compatível com a OpenAI.

A integração foi realizada utilizando o SDK da OpenAI, evitando a necessidade de implementar manualmente as requisições HTTP.

Uma alternativa seria realizar as chamadas diretamente com uma biblioteca HTTP, mas o SDK escolhido já disponibiliza recursos para estruturar as mensagens e enviar os parâmetros de geração ao modelo.

### 2.3. Separação de responsabilidades

O código foi dividido em módulos para facilitar a manutenção, os testes e a compreensão da aplicação.

Uma alternativa seria manter toda a implementação em um único arquivo. Entretanto, essa abordagem dificultaria a manutenção e concentraria a interface, a comunicação com a IA e as regras de negócio no mesmo lugar.

A separação adotada permite modificar ou testar cada parte de maneira mais independente.

### 2.4. Configurações externas

As informações necessárias para a comunicação com a LLM foram armazenadas em variáveis de ambiente, utilizando o arquivo `.env`.

O arquivo `.env.example` foi incluído para demonstrar quais configurações são necessárias, enquanto o `.gitignore` impede que informações locais e credenciais sejam enviadas ao repositório.

Também foram disponibilizados parâmetros configuráveis:

- `LLM_BASE_URL`: endereço da API.
- `LLM_MODEL`: modelo utilizado.
- `LLM_API_KEY`: chave de acesso.
- `LLM_MAX_TOKENS`: limite de tokens da resposta, com valor padrão de 4096.
- `LLM_TEMPERATURE`: parâmetro de geração.
- `LLM_TIMEOUT`: tempo limite da comunicação.

As configurações são lidas pelo módulo `config.py`, que verifica a presença dos valores obrigatórios e a validade dos parâmetros numéricos.

Uma alternativa seria manter esses valores diretamente no código, mas isso reduziria a flexibilidade da aplicação e dificultaria sua adaptação a diferentes ambientes.

### 2.5. Tratamento de erros, logs e testes automatizados

Foram adicionados mecanismos de tratamento de exceções e registros de execução para acompanhar o processamento da aplicação e facilitar a identificação de problemas.

Os logs registram eventos como início e conclusão do processamento, falhas de conexão, erros de autenticação e tempo limite excedido. Também foi adotado o cuidado de não registrar chaves de API ou credenciais.

Para verificar o comportamento da aplicação, foi utilizada a biblioteca `unittest`, junto com `unittest.mock`. Essa abordagem permite simular falhas e respostas sem depender de chamadas reais à LLM.

Uma alternativa seria realizar todas as verificações diretamente com o serviço institucional, mas isso tornaria os testes dependentes da disponibilidade da infraestrutura e dificultaria a reprodução de cenários de erro.

## 3. Testes realizados

Na versão atual do projeto, foram implementados **18 testes automatizados**, distribuídos entre três arquivos:

- `test_organizer.py`: 11 testes relacionados à validação da entrada, processamento e tratamento de erros.
- `test_llm.py`: 1 teste para verificar o envio dos parâmetros configurados à API.
- `test_config.py`: 6 testes relacionados à validação das configurações.

Os cenários e resultados estão apresentados a seguir.

| Teste | Entrada/situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Entrada vazia | Texto vazio | Solicitar o enunciado | Conforme esperado |
| Entrada contendo apenas espaços | Texto com espaços em branco | Solicitar o enunciado | Conforme esperado |
| Configuração inválida | Erro simulado nas configurações | Exibir mensagem de configuração | Conforme esperado |
| Falha de conexão | Erro de conexão simulado | Exibir mensagem de conexão | Conforme esperado |
| Tempo limite excedido | Timeout simulado | Exibir mensagem de timeout | Conforme esperado |
| Falha de autenticação | Erro de autenticação simulado | Exibir mensagem de autenticação | Conforme esperado |
| Erro no serviço de IA | Erro do serviço simulado | Exibir mensagem de erro do serviço | Conforme esperado |
| Resposta nula | Retorno `None` | Informar que a resposta é inválida | Conforme esperado |
| Resposta vazia | Texto vazio retornado | Informar que a resposta é inválida | Conforme esperado |
| Resposta contendo apenas espaços | Texto com espaços em branco | Informar que a resposta é inválida | Conforme esperado |
| Resposta válida | Conteúdo textual retornado | Retornar o conteúdo recebido | Conforme esperado |
| Envio dos parâmetros configurados | Configurações simuladas e chamada à API mockada | Utilizar os parâmetros definidos na configuração | Conforme esperado |
| API key ausente | Variável obrigatória não configurada | Gerar erro de configuração | Conforme esperado |
| URL base ausente | Variável obrigatória não configurada | Gerar erro de configuração | Conforme esperado |
| Modelo ausente | Variável obrigatória não configurada | Gerar erro de configuração | Conforme esperado |
| Limite de tokens igual a zero | `LLM_MAX_TOKENS=0` | Rejeitar o valor inválido | Conforme esperado |
| Temperatura inválida | Valor fora do intervalo permitido ou inválido | Rejeitar a configuração | Conforme esperado |
| Timeout igual a zero | `LLM_TIMEOUT=0` | Rejeitar o valor inválido | Conforme esperado |

**Comando utilizado:**

```bash
python -m unittest -v
```

**Resultado da execução mais recente:** 18 testes executados com sucesso, sem falhas ou erros.

Os testes utilizam recursos de simulação (*mocks*) para verificar o comportamento da aplicação sem depender de chamadas reais ao modelo. Assim, os cenários de erro podem ser reproduzidos de maneira controlada.

Além dos testes automatizados, foi realizada uma execução funcional utilizando a LLM institucional no ambiente Devel. A aplicação recebeu um enunciado acadêmico e retornou as informações organizadas, demonstrando o funcionamento da integração entre a interface, a lógica Python e o modelo de linguagem.

Durante os testes no Devel, foram observadas situações em que o histórico de execução apresentava falha de conexão antes da conclusão do processamento. A análise dos logs mostrou que algumas requisições continuavam sendo processadas, e a aplicação também foi validada com sucesso pelo acesso direto à interface pública do ambiente.

Posteriormente, foram identificadas respostas incompletas da LLM, que passaram a ser investigadas por meio dos logs do contêiner. A análise desse problema e a solução aplicada estão descritas na seção 5.

## 4. Validação em ambiente limpo

Para verificar se o projeto poderia ser executado por outra pessoa seguindo as instruções do README, foi criado um novo ambiente virtual, separado do ambiente de desenvolvimento original.

Essa validação inicial foi realizada com:

- Python 3.12.10.
- Instalação das dependências por meio de `requirements.txt`.
- Execução dos 12 testes automatizados existentes naquele momento.
- Inicialização da aplicação com `python app.py`.
- Acesso à interface pelo endereço local `http://127.0.0.1:8080/`.

Todos os 12 testes passaram no ambiente recém-criado.

A interface também foi carregada corretamente no navegador. Foi testado o envio de um enunciado vazio, e a aplicação apresentou a mensagem esperada: "Por favor, insira o enunciado da atividade."

Durante essa verificação, foi observado que o endereço `0.0.0.0`, utilizado pelo servidor para escutar conexões, não deve ser usado diretamente no navegador. O acesso local foi realizado corretamente por meio de `127.0.0.1`.

Posteriormente, foram adicionados seis testes específicos para a validação das configurações, totalizando 18 testes na versão atual. A suíte completa de 18 testes foi executada com sucesso no ambiente de desenvolvimento.

Dessa forma, a validação em ambiente limpo comprovou a instalação das dependências, a execução dos testes existentes naquele momento e o funcionamento da interface. A execução posterior da suíte completa confirmou também os novos testes de configuração.

## 5. Dificuldades e limitações encontradas

Uma das principais dificuldades foi realizar a comunicação com a LLM institucional.

Inicialmente, a aplicação era executada localmente, mas as requisições ao endpoint institucional não funcionavam. Durante a investigação, foi identificado que o serviço aceitava chamadas apenas a partir do ambiente Devel disponibilizado pelo programa.

Para contornar essa limitação, foi necessário:

1. Criar um `Dockerfile` para empacotar a aplicação.
2. Construir uma imagem Docker compatível com o ambiente.
3. Exportar a imagem para um arquivo `.tar`.
4. Enviar a imagem ao ambiente Devel.
5. Configurar a porta e as variáveis de ambiente do contêiner.

Também foi necessário adaptar a comunicação HTTPS para aceitar o certificado utilizado pelo serviço institucional. No código, foi utilizado `verify=False` no cliente HTTP, desativando a verificação do certificado TLS. Essa configuração foi necessária para a infraestrutura disponibilizada pelo programa, mas representa uma limitação de segurança e não deve ser considerada uma prática adequada para aplicações em produção.

Outro ajuste foi aumentar o tempo limite das requisições, considerando o tempo de resposta do modelo.

### 5.1. Ajuste do limite de tokens da LLM

Durante os testes no ambiente Devel, foram identificadas respostas incompletas do modelo. Os logs registraram a mensagem `Resposta sem conteúdo textual`, acompanhada de `finish_reason=length`, indicando que a geração havia atingido o limite de tokens configurado.

Inicialmente, a variável de ambiente `LLM_MAX_TOKENS` estava definida com o valor 1024. Esse limite se mostrou insuficiente para algumas respostas do Organizador de Atividades Acadêmicas, que precisa apresentar as informações organizadas em cinco partes: objetivo, requisitos, prazo, orientações e checklist.

Após analisar os registros, o limite foi aumentado para 4096 no ambiente Devel. Depois dessa alteração, a aplicação conseguiu gerar a resposta corretamente durante o teste funcional.

Para manter a configuração consistente, o valor padrão também foi atualizado no `config.py` e no arquivo `.env.example`.

A alteração foi validada por meio de uma nova execução dos testes automatizados. Os 18 testes passaram sem falhas ou erros.

Esse ajuste demonstrou a importância de observar os registros de execução e considerar os limites de geração do modelo durante a integração com serviços de IA.

Como limitação, a aplicação depende da disponibilidade da LLM institucional e do ambiente necessário para acessá-la. Por esse motivo, os testes automatizados foram preparados para funcionar sem chamadas reais ao modelo, permitindo verificar a lógica da aplicação mesmo quando o serviço não está disponível.

## 6. Utilização de inteligência artificial durante o desenvolvimento

O ChatGPT foi utilizado como ferramenta de apoio durante o desenvolvimento do projeto.

A ferramenta auxiliou em atividades como:

- Compreensão de conceitos relacionados à integração com LLMs e APIs.
- Organização da estrutura do projeto e separação de responsabilidades.
- Análise de possíveis erros e interpretação de mensagens do terminal e dos logs.
- Implementação e revisão de mecanismos de tratamento de exceções.
- Elaboração e ampliação dos testes automatizados.
- Revisão da documentação e das instruções de execução.

As sugestões recebidas foram analisadas antes de serem incorporadas ao projeto. Quando necessário, foram adaptadas à estrutura existente e às condições do ambiente institucional.

A verificação foi realizada por meio da leitura do código, da execução de comandos no terminal, dos testes automatizados e das validações no ambiente Devel.

Dessa forma, a inteligência artificial foi utilizada como apoio ao processo de desenvolvimento, enquanto as decisões de implementação e a verificação dos resultados foram realizadas de forma iterativa.

## 7. Reflexão sobre o desenvolvimento

O desenvolvimento do projeto permitiu compreender melhor como uma aplicação Python pode se comunicar com um modelo de linguagem por meio de uma API.

Também foi possível praticar conceitos de organização de código, separação de responsabilidades, variáveis de ambiente, tratamento de exceções, testes automatizados, registros de execução e utilização de Docker.

Uma das principais aprendizagens foi perceber que integrar uma LLM não significa apenas enviar um texto e receber uma resposta. É necessário considerar falhas de comunicação, configurações, disponibilidade do serviço e validação do conteúdo retornado.

A competência que mais desenvolvi durante o projeto foi a capacidade de integrar diferentes partes de uma aplicação e investigar problemas de execução, utilizando logs, testes e ferramentas de desenvolvimento para compreender o comportamento do sistema.

Como aspecto a melhorar, pretendo aprofundar meus conhecimentos em Python e em testes automatizados, além de estudar práticas de segurança e implantação de aplicações que utilizam serviços externos.

O projeto contribuiu para ampliar meus conhecimentos sobre desenvolvimento de software e integração de inteligência artificial em aplicações práticas, além de reforçar a importância de desenvolver soluções organizadas, testáveis e documentadas.