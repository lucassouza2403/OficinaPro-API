from datetime import datetime, timezone

from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///oficinapro.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# - Modelos ----------

class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50))


class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    placa = db.Column(db.String(10), nullable=False, unique=True)
    ano = db.Column(db.Integer, nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey("cliente.id"), nullable=False)
    modelo = db.Column(db.String(50))
    marca = db.Column(db.String(50))


class OrdemServico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_entrada = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )
    descricao_problema = db.Column(db.String(300), nullable=False)
    servico_realizado = db.Column(db.String(250))
    valor = db.Column(db.Float, nullable=False, default=0)
    status = db.Column(db.String(30), nullable=False, default="ABERTA")
    veiculo_id = db.Column(db.Integer, db.ForeignKey("veiculo.id"), nullable=False)


# ---------- Rotas de clientes ----------

def cliente_para_dict(cliente):
    return {
        "id": cliente.id,
        "nome": cliente.nome,
        "telefone": cliente.telefone,
        "email": cliente.email,
    }


@app.route("/clientes", methods=["GET"])
def listar_clientes():
    clientes = db.session.execute(db.select(Cliente)).scalars().all()
    return jsonify([cliente_para_dict(c) for c in clientes])

@app.route("/clientes/<int:id>", methods=["GET"])
def buscar_cliente(id):
    cliente = db.session.get(Cliente, id)
    if cliente is None:
        return jsonify({"erro":"Cliente nao existe"}), 404

    return jsonify(cliente_para_dict(cliente))

# Cria as tabelas depois que todos os modelos foram definidos
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)  # use debug apenas em desenvolvimento