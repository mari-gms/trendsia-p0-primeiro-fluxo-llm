# Relatório de Execução
## Organizador de Atividades Acadêmicas

**Projeto:** Programa de Capacitação em Desenvolvimento de Agentes de IA – Trends IA

**Etapa:** P0 – Primeiro fluxo com LLM

**Desenvolvedora:** Mariana da Silva Gomes

## 1. Evolução do projeto

O projeto foi desenvolvido com o objetivo de facilitar a interpretação e a organização de enunciados de atividades acadêmicas.

Inicialmente, foi construída uma aplicação simples utilizando Python e Gradio, permitindo que o estudante inserisse o enunciado de uma atividade e recebesse uma resposta organizada por meio de uma LLM.

Durante a evolução, o código foi dividido em módulos com responsabilidades distintas:

- `app.py`: interface gráfica da aplicação.
- `organizer.py`: validação da entrada, organização da atividade e tratamento de erros.
- `llm.py`: comunicação com a LLM institucional.
- `config.py`: leitura e validação das configurações necessárias.

Também foram adicionados mecanismos de tratamento de erros, registros de execução (logs), testes automatizados e documentação.

## 2. Decisões técnicas

### 2.1. Utilização de Python e Gradio

Python foi escolhido pela simplicidade e pela disponibilidade de bibliotecas para integração com modelos de linguagem. O Gradio foi utilizado para construir uma interface web simples, sem a necessidade de desenvolver um front-end separado.

Uma alternativa seria criar uma interface utilizando HTML, CSS e JavaScript, mas isso aumentaria o escopo inicial do projeto.

### 2.2. Integração com a LLM institucional

Foi utilizado o endpoint institucional disponibilizado pelo programa Trends IA, por meio de uma API compatível com a OpenAI.

A integração foi realizada utilizando o SDK da OpenAI, evitando a necessidade de implementar manualmente as requisições HTTP.

### 2.3. Separação de responsabilidades

O código foi dividido em módulos para facilitar a manutenção, os testes e a compreensão da aplicação. Essa organização evita concentrar a interface, a comunicação com a IA e as regras de negócio em um único arquivo.

### 2.4. Configurações externas

As informações necessárias para a comunicação com a LLM foram armazenadas em variáveis de ambiente, utilizando o arquivo `.env`.

O arquivo `.env.example` foi incluído para demonstrar quais configurações são necessárias, enquanto o `.gitignore` impede que informações locais e credenciais sejam enviadas ao repositório.

### 2.5. Testes sem dependência da LLM

Foi utilizada a biblioteca `unittest`, junto com `unittest.mock`, para testar o comportamento da aplicação sem depender de chamadas reais ao modelo.

Essa abordagem permite simular situações como falha de conexão, tempo limite excedido, erro de autenticação e respostas inválidas.

## 3. Testes realizados

Foram implementados testes automatizados para verificar o comportamento da função responsável por organizar as atividades.

| Cenário | Resultado esperado | Resultado obtido |
|---|---|---|
| Entrada vazia | Solicitar o enunciado | Conforme esperado |
| Entrada contendo apenas espaços | Solicitar o enunciado | Conforme esperado |
| Configuração inválida | Exibir mensagem de configuração | Conforme esperado |
| Falha de conexão | Exibir mensagem de conexão | Conforme esperado |
| Tempo limite excedido | Exibir mensagem de timeout | Conforme esperado |
| Falha de autenticação | Exibir mensagem de autenticação | Conforme esperado |
| Erro no serviço de IA | Exibir mensagem de erro do serviço | Conforme esperado |
| Resposta nula | Informar que a resposta é inválida | Conforme esperado |
| Resposta vazia | Informar que a resposta é inválida | Conforme esperado |
| Resposta contendo apenas espaços | Informar que a resposta é inválida | Conforme esperado |
| Resposta válida | Retornar o conteúdo recebido | Conforme esperado |

**Comando utilizado:**

```bash
python -m unittest test_organizer -v
```

**Resultado:** 11 testes executados com sucesso.

Além dos testes automatizados, foi realizada uma execução funcional utilizando a LLM institucional no ambiente Devel. A aplicação recebeu um enunciado acadêmico e retornou as informações organizadas, demonstrando o funcionamento da integração entre a interface, a lógica Python e o modelo de linguagem.

## 4. Dificuldades e limitações encontradas

Uma das principais dificuldades foi realizar a comunicação com a LLM institucional.

Inicialmente, a aplicação era executada localmente, mas as requisições ao endpoint institucional não funcionavam. Durante a investigação, foi identificado que o serviço aceitava chamadas apenas a partir do ambiente Devel disponibilizado pelo programa.

Para solucionar essa limitação, foi necessário:

1. Criar um `Dockerfile` para empacotar a aplicação.
2. Construir uma imagem Docker compatível com a arquitetura exigida pelo ambiente.
3. Exportar a imagem para um arquivo `.tar`.
4. Enviar a imagem ao ambiente Devel.
5. Configurar a porta e as variáveis de ambiente do contêiner.

Também foi necessário configurar a comunicação HTTPS para aceitar o certificado utilizado pelo serviço institucional e definir um tempo limite maior para as requisições, considerando o tempo de resposta do modelo.

Como limitação, a aplicação depende da disponibilidade da LLM institucional e do ambiente necessário para acessá-la.

## 5. Utilização de inteligência artificial durante o desenvolvimento

A inteligência artificial foi utilizada como ferramenta de apoio durante o desenvolvimento do projeto.

O ChatGPT auxiliou na compreensão de conceitos, na estruturação do código, na identificação de possíveis erros, na implementação do tratamento de exceções e na elaboração dos testes automatizados e da documentação.

As sugestões recebidas foram analisadas e verificadas por meio da leitura do código, da execução de comandos e de testes no ambiente local e no Devel.

A implementação e a validação do projeto foram realizadas de forma iterativa, com análise dos resultados obtidos a cada etapa.

## 6. Reflexão sobre o desenvolvimento

O desenvolvimento do projeto permitiu compreender melhor como uma aplicação Python pode se comunicar com um modelo de linguagem por meio de uma API.

Também foi possível praticar conceitos de organização de código, separação de responsabilidades, variáveis de ambiente, tratamento de exceções, testes automatizados e utilização de Docker.

Uma das principais aprendizagens foi perceber que integrar uma LLM não significa apenas enviar um texto e receber uma resposta. É necessário considerar falhas de comunicação, configurações, disponibilidade do serviço e validação do conteúdo retornado.

O projeto também demonstrou a importância de testar diferentes cenários, inclusive situações em que a aplicação não funciona como esperado.

A experiência contribuiu para ampliar meus conhecimentos sobre desenvolvimento de software e integração de inteligência artificial em aplicações práticas.