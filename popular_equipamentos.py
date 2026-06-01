from app import app
from models import db, Equipamento

with app.app_context():

    # Samsung S01 até S35
    for i in range(1, 36):
        numero = f"S{i:02}"

        if not Equipamento.query.filter_by(numero=numero).first():
            db.session.add(
                Equipamento(
                    numero=numero,
                    marca="Samsung"
                )
            )

    # Positivo P01 até P16
    for i in range(1, 17):
        numero = f"P{i:02}"

        if not Equipamento.query.filter_by(numero=numero).first():
            db.session.add(
                Equipamento(
                    numero=numero,
                    marca="Positivo"
                )
            )

    # Multilaser M01 até M09
    for i in range(1, 10):
        numero = f"M{i:02}"

        if not Equipamento.query.filter_by(numero=numero).first():
            db.session.add(
                Equipamento(
                    numero=numero,
                    marca="Multilaser"
                )
            )

    db.session.commit()

print("Equipamentos cadastrados com sucesso!")