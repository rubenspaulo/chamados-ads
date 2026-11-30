from flask import Flask, jsonify, request

app = Flask(__name__)

chamados: list[dict] = []
proximo_id: int = 1


def buscar_chamado_por_id(chamado_id: int) -> dict | None:
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado
    return None


@app.get("/")
def index():
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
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
    return jsonify(chamados), 200


@app.get("/chamados/<int:chamado_id>")
def obter_chamado(chamado_id: int):
    chamado = buscar_chamado_por_id(chamado_id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(chamado), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)