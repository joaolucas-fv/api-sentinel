<div align="center">

# API Sentinel

**Segurança de APIs REST com Python e FastAPI**

Um laboratório prático sobre autenticação, autorização e controle de acesso.

<br>

`Python` · `FastAPI` · `Pytest` · `HTTPX`

</div>

---

## Sobre o projeto

O **API Sentinel** é um projeto introdutório desenvolvido para praticar conceitos de segurança da informação por meio de uma API REST que simula o gerenciamento de pedidos de uma empresa fictícia.

A aplicação utiliza tokens para identificar usuários e controlar o acesso às informações. Cada usuário pode consultar apenas os pedidos associados à sua identificação.

### Resumo

| Característica | Descrição |
|:---|:---|
| Projeto | API Sentinel |
| Linguagem | Python |
| Framework | FastAPI |
| Testes | Pytest e HTTPX |
| Ambiente | GitHub Codespaces |
| Nível | Introdutório |
| Status | Desenvolvido e testado |

---

## Funcionalidades

- Autenticação por tokens fictícios.
- Identificação do usuário durante as requisições.
- Controle de acesso aos pedidos.
- Bloqueio de requisições com tokens inválidos.
- Testes automatizados das funcionalidades principais.

## Como funciona

A aplicação possui dois usuários fictícios, cada um associado a um token e a um pedido.

| Usuário | Token | Pedido |
|:---:|:---|:---|
| 1 | `token-usuario-1` | Teclado |
| 2 | `token-usuario-2` | Mouse |

Quando uma requisição é enviada para `/pedidos`, a API verifica o token recebido no cabeçalho de autorização e identifica o usuário.

A resposta contém somente os pedidos associados a esse usuário. Quando o token não é reconhecido, o acesso é recusado com o código HTTP `401 Unauthorized`.

## Endpoints

| Método | Endpoint | Descrição | Acesso |
|:---:|:---|:---|:---:|
| GET | `/` | Verifica se a API está funcionando | Público |
| GET | `/pedidos` | Consulta os pedidos do usuário | Protegido |

A documentação interativa da API é disponibilizada pelo FastAPI em `/docs`.

---

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|:---|:---|
| Python | Desenvolvimento da aplicação |
| FastAPI | Construção da API REST |
| HTTPX | Suporte aos testes |
| Pytest | Execução dos testes automatizados |
| Git | Controle de versão |
| GitHub | Hospedagem do repositório |
| GitHub Codespaces | Ambiente de desenvolvimento |

---

## Executando o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/joaolucas-fv/api-sentinel.git
```

### 2. Acessar a pasta

```bash
cd api-sentinel
```

### 3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Iniciar a aplicação

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Acessar a documentação

Com a aplicação em execução, abra:

```text
http://127.0.0.1:8000/docs
```

No GitHub Codespaces, também é possível acessar a aplicação pela aba **Portas**, selecionando a porta `8000`.

---

## Testes automatizados

Foram desenvolvidos quatro testes utilizando Pytest e FastAPI TestClient.

| Cenário | Resultado esperado |
|:---|:---|
| Rota inicial | HTTP 200 |
| Acesso do usuário 1 | Retorna somente seu pedido |
| Acesso do usuário 2 | Retorna somente seu pedido |
| Token inválido | HTTP 401 |

Para executar os testes:

```bash
python -m pytest -v
```

**Resultado obtido durante o desenvolvimento: 4 testes aprovados.**

---

## Evidências

As capturas abaixo registram o funcionamento da API e os resultados dos testes realizados.

| Evidência | Descrição |
|:---|:---|
| [01 — API funcionando](evidencias/01-api-funcionando.png) | Resposta da rota inicial |
| [02 — Usuário 1](evidencias/02-acesso-usuario-1.png) | Consulta do pedido do primeiro usuário |
| [03 — Usuário 2](evidencias/03-acesso-usuario-2.png) | Consulta do pedido do segundo usuário |
| [04 — Token inválido](evidencias/04-token-invalido-401.png) | Bloqueio de acesso com HTTP 401 |
| [05 — Testes automatizados](evidencias/05-testes-automatizados.png) | Execução dos quatro testes |

---

## Limitações

O API Sentinel foi desenvolvido exclusivamente para fins educacionais e não deve ser utilizado em produção.

- Os tokens são fictícios e estão definidos diretamente no código.
- Os pedidos são armazenados em memória, sem banco de dados.
- A autenticação é uma simulação simplificada e não utiliza mecanismos próprios de aplicações reais.

## Aprendizados

Durante o desenvolvimento, foram praticados conceitos de desenvolvimento de APIs REST, autenticação, autorização, controle de acesso, respostas HTTP e testes automatizados com Python.

---

<div align="center">

**API Sentinel**

Projeto de estudo em Segurança da Informação.

</div>