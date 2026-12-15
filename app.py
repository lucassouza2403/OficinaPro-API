from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///oficinapro.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)



class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50))

with app.app_context():
    db.create_all()


class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    placa = db.Column(db.String(10), nullable=False, unique=True)
    ano = db.Column(db.Integer, nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    modelo = db.Column(db.String(50))
    marca = db.Column(db.String(50))

from datetime import datetime

class OrdemServico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_entrada = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    descricao_problema = db.Column(db.String(300), nullable=False)
    servico_realizado = db.Column(db.String(250))
    valor = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(30), nullable=False, default='ABERTA')
    veiculo_id = db.Column(db.Integer, db.ForeignKey('veiculo.id'), nullable=False)