# API de Chamados de Suporte

## 1. Estudante
Rubens Paulo Rodrigues Parente

## 2. Objetivo do Projeto
Implementar o CRUD completo de chamados de suporte em memória com Flask, documentar as rotas com Flasgger (Swagger 2.0) e registrar os testes manuais executados pela Swagger UI.

## 3. Instalação das Dependências
Com o `uv` instalado no ambiente, instale as dependências a partir do `uv.lock` executando:

```bash
uv sync --locked
```

## 4. Execução da Aplicação
Para iniciar a aplicação Flask (inclusive no GitHub Codespaces), execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 5. Documentação da API (Flasgger / Swagger 2.0)
Com a aplicação em execução, acesse:
- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificação OpenAPI / Swagger JSON:** `http://localhost:5000/apispec_1.json`

## 6. Endpoints e Respostas Esperadas

- **`GET /`** — Retorna status `200` com `{"mensagem": "API de chamados em funcionamento"}`.
- **`POST /chamados`** — Cadastra um chamado recebendo `titulo`, `descricao`, `solicitante` e `prioridade`, define `status` inicial como `"aberto"` e gera um `id` inteiro único. Retorna status `201` com o objeto criado.
- **`GET /chamados`** — Retorna status `200` com um array JSON contendo todos os chamados (ou `[]` quando vazio).
- **`GET /chamados/{id}`** — Retorna status `200` com o chamado correspondente ou `404` com `{"mensagem": "Chamado não encontrado"}` quando inexistente.
- **`PUT /chamados/{id}`** — Atualiza `titulo`, `descricao`, `solicitante`, `status` e `prioridade` preservando o `id`. Retorna status `200` com o chamado atualizado ou `404` quando inexistente.
- **`DELETE /chamados/{id}`** — Remove o chamado e retorna status `204` sem corpo, ou `404` quando inexistente.

### Exemplo de Cadastro (`POST /chamados`)

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```