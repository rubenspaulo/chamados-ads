# Registro de Testes Manuais — Swagger UI

Estudante: Rubens Paulo Rodrigues Parente

## Passo 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` e array vazio `[]`.
- **Status e resultado observados:** Status `200`, corpo `[]`.
- **Situação:** Sucesso

## Passo 2 — Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados` (duas requisições distintas)
- **JSON enviado (Chamado 1):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **JSON enviado (Chamado 2):**
```json
{
  "titulo": "Projetor sem sinal HDMI",
  "descricao": "O projetor da sala 02 não reconhece o notebook.",
  "solicitante": "Bruno",
  "prioridade": "alta"
}
```
- **Resultado esperado:** Status `201` em ambos, com IDs distintos e `status` inicial `"aberto"`.
- **Status e resultado observados:** Status `201` nos dois cadastros, com `id: 1` e `id: 2` e `"status": "aberto"`.
- **Situação:** Sucesso

## Passo 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` e array com os dois registros cadastrados.
- **Status e resultado observados:** Status `200` e array contendo os chamados de ID 1 e ID 2.
- **Situação:** Sucesso

## Passo 4 — Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/{id}` para o primeiro e para o segundo ID retornado
- **Resultado esperado:** Status `200` e os dados correspondentes a cada chamado.
- **Status e resultado observados:** Status `200` em ambas as consultas, retornando os dados exatos de cada chamado.
- **Situação:** Sucesso

## Passo 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/{id}` (usando o ID do primeiro chamado)
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão - corrigido",
  "descricao": "A impressora do laboratório voltou à rede após reiniciar o switch.",
  "solicitante": "Ana",
  "status": "resolvido",
  "prioridade": "media"
}
```
- **Resultado esperado:** Status `200`, mesmo ID e campos atualizados.
- **Status e resultado observados:** Status `200`, mesmo ID e campos atualizados conforme enviado.
- **Situação:** Sucesso

## Passo 6 — Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/{id}` para o primeiro e para o segundo ID
- **Resultado esperado:** Status `200` em ambos, primeiro chamado atualizado e segundo preservado.
- **Status e resultado observados:** Status `200` em ambos, primeiro com dados atualizados e segundo inalterado.
- **Situação:** Sucesso

## Passo 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/{id}` (usando o ID do primeiro chamado)
- **Resultado esperado:** Status `204`, sem corpo.
- **Status e resultado observados:** Status `204`, corpo vazio.
- **Situação:** Sucesso

## Passo 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/{id}` (usando o ID do primeiro chamado, já excluído)
- **Resultado esperado:** Status `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** Status `404` e `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso

## Passo 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` e array contendo apenas o segundo chamado.
- **Status e resultado observados:** Status `200` e array contendo somente o segundo chamado.
- **Situação:** Sucesso

## Passo 10 — Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
- **JSON enviado no PUT:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Registro não existe.",
  "solicitante": "Ana",
  "status": "aberto",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** Status `404` em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados:** Status `404` no `PUT` e no `DELETE`, mantendo o segundo chamado intacto.
- **Situação:** Sucesso