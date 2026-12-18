import os
import sqlite3
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "mural.db")


def conectar():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela():
    with conectar() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS recados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                autor TEXT NOT NULL,
                mensagem TEXT NOT NULL,
                criado_em TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
            )"""
        )


criar_tabela()


@app.route("/")
def inicio():
    return send_from_directory("static", "index.html")


@app.route("/api/recados", methods=["GET"])
def listar():
    with conectar() as conn:
        linhas = conn.execute(
            "SELECT id, autor, mensagem, criado_em FROM recados ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(l) for l in linhas])


@app.route("/api/recados", methods=["POST"])
def criar():
    dados = request.get_json(silent=True) or {}
    autor = (dados.get("autor") or "").strip()[:40]
    mensagem = (dados.get("mensagem") or "").strip()[:300]
    if not autor or not mensagem:
        return jsonify({"erro": "Preencha o nome e o recado."}), 400
    with conectar() as conn:
        conn.execute(
            "INSERT INTO recados (autor, mensagem) VALUES (?, ?)", (autor, mensagem)
        )
    return jsonify({"ok": True}), 201


@app.route("/api/recados/<int:recado_id>", methods=["DELETE"])
def apagar(recado_id):
    with conectar() as conn:
        conn.execute("DELETE FROM recados WHERE id = ?", (recado_id,))
    return jsonify({"ok": True})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
