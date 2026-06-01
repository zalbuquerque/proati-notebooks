from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Equipamento(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    numero = db.Column(
        db.String(10),
        unique=True,
        nullable=False
    )

    marca = db.Column(
        db.String(20),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="Disponivel"
    )

    def __repr__(self):
        return f"<Equipamento {self.numero}>"
    
from datetime import datetime

class Emprestimo(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    turma = db.Column(
        db.String(50),
        nullable=False
    )

    professor = db.Column(
        db.String(100),
        nullable=False
    )

    responsavel1 = db.Column(db.String(100))
    responsavel2 = db.Column(db.String(100))
    responsavel3 = db.Column(db.String(100))
    responsavel4 = db.Column(db.String(100))

    data_saida = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    devolvido = db.Column(
        db.Boolean,
        default=False
    )   
    
class ItemEmprestimo(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    emprestimo_id = db.Column(
        db.Integer,
        db.ForeignKey("emprestimo.id")
    )

    equipamento_id = db.Column(
        db.Integer,
        db.ForeignKey("equipamento.id")
    )