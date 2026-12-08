from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST em Flask para gerenciamento de chamados de suporte em memória.",
        "version": "1.0.0",
    },
    "tags": [
        {
            "name": "Status",
            "description": "Verificação inicial de disponibilidade da API.",
        },
        {
            "name": "Chamados",
            "description": "Operações de cadastro, consulta, atualização e remoção de chamados.",
        },
    ],
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

chamados: list[dict] = []
proximo_id: int = 1


def buscar_chamado_por_id(chamado_id: int) -> dict | None:
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado
    return None


@app.get("/")
def index():
    """
    Verifica se a API está em funcionamento.
    ---
    tags:
      - Status
    responses:
      200:
        description: API ativa e respondendo corretamente.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastra um novo chamado de suporte.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do chamado a ser cadastrado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso e status inicial definido como aberto.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    global proximo_id

    dados = request.get_json(silent=True) or {}

    novo_chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto",
    }

    proximo_id += 1
    chamados.append(novo_chamado)

    return jsonify(novo_chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados em memória.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados (pode estar vazia).
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def obter_chamado(chamado_id: int):
    """
    Consulta um chamado específico pelo identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado.
        example: 1
    responses:
      200:
        description: Chamado encontrado.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado_por_id(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id: int):
    """
    Atualiza os campos editáveis de um chamado existente preservando o ID.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado a ser atualizado.
        example: 1
      - in: body
        name: body
        required: true
        description: Novos valores para os campos editáveis do chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão - resolvido
            descricao:
              type: string
              example: Cabo de rede substituído e fila normalizada.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: resolvido
            prioridade:
              type: string
              example: baixa
    responses:
      200:
        description: Chamado atualizado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão - resolvido
            descricao:
              type: string
              example: Cabo de rede substituído e fila normalizada.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: resolvido
            prioridade:
              type: string
              example: baixa
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado_por_id(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    dados = request.get_json(silent=True) or {}

    chamado["titulo"] = dados.get("titulo")
    chamado["descricao"] = dados.get("descricao")
    chamado["solicitante"] = dados.get("solicitante")
    chamado["status"] = dados.get("status")
    chamado["prioridade"] = dados.get("prioridade")

    return jsonify(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def remover_chamado(chamado_id: int):
    """
    Remove um chamado existente pelo identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado a ser removido.
        example: 1
    responses:
      204:
        description: Chamado removido com sucesso, sem conteúdo no corpo.
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = buscar_chamado_por_id(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    chamados.remove(chamado)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)