# API de Chamados de Suporte

## 1. Estudante
Rubens Paulo Rodrigues Parente

## 2. Objetivo do Projeto
Evoluir a API Flask de chamados de suporte implementando cadastro, listagem e consulta de chamados por identificador em memória, mantendo a estrutura gerenciada com `uv` e a rota inicial `GET /`.

## 3. Como Instalar as Dependências
Com o `uv` instalado no ambiente, sincronize as dependências travadas no lockfile executando:

```bash
uv sync --locked
```

## 4. Como Executar a Aplicação
Para iniciar a aplicação Flask (inclusive no GitHub Codespaces), execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 5. Endpoints e Respostas Esperadas

### Rota inicial — `GET /`
Verifica se a API está em execução:

```bash
curl -i http://localhost:5000/
```

Resposta esperada (`200 OK`, `Content-Type: application/json`):

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### Cadastrar chamado — `POST /chamados`
Exemplo de cadastro via `curl`:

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

Resposta esperada (`201 Created`, `Content-Type: application/json`):

```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```

### Listar chamados — `GET /chamados`
Retorna `200 OK` com a lista de chamados em JSON (ou `[]` quando não houver chamados cadastrados):

```bash
curl -i http://localhost:5000/chamados
```

### Consultar por identificador — `GET /chamados/{id}`
Retorna `200 OK` com os dados do chamado quando encontrado, ou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}` quando inexistente:

```bash
curl -i http://localhost:5000/chamados/1
curl -i http://localhost:5000/chamados/999
```