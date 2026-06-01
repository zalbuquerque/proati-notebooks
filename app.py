from flask import Flask, render_template, request
from models import db, Equipamento

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///chromebooks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/equipamentos")
def equipamentos():
    samsung = Equipamento.query.filter_by(
        marca="Samsung"
    ).order_by(Equipamento.numero).all()

    positivo = Equipamento.query.filter_by(
        marca="Positivo"
    ).order_by(Equipamento.numero).all()

    multilaser = Equipamento.query.filter_by(
        marca="Multilaser"
    ).order_by(Equipamento.numero).all()

    disponiveis = Equipamento.query.filter_by(
        status="Disponivel"
    ).count()

    emprestados = Equipamento.query.filter_by(
        status="Emprestado"
    ).count()

    manutencao = Equipamento.query.filter_by(
        status="Manutencao"
    ).count()

    return render_template(
        "equipamentos.html",
        samsung=samsung,
        positivo=positivo,
        multilaser=multilaser,
        disponiveis=disponiveis,
        emprestados=emprestados,
        manutencao=manutencao
    )
@app.route("/emprestimos", methods=["GET", "POST"])
def emprestimos():
    if request.method == "POST":

        turma = request.form.get("turma")
        professor = request.form.get("professor")

        responsavel1 = request.form.get("responsavel1")
        responsavel2 = request.form.get("responsavel2")
        responsavel3 = request.form.get("responsavel3")
        responsavel4 = request.form.get("responsavel4")

        equipamentos = request.form.getlist("equipamentos")

        print("\n===== NOVO EMPRÉSTIMO =====")
        print("Turma:", turma)
        print("Professor:", professor)

        print("Responsáveis:")

        if responsavel1:
            print("-", responsavel1)

        if responsavel2:
            print("-", responsavel2)

        if responsavel3:
            print("-", responsavel3)

        if responsavel4:
            print("-", responsavel4)
            
        print("\nEquipamentos:")

        for equipamento_id in equipamentos:

            equipamento = db.session.get(
                Equipamento,
                int(equipamento_id)
            )

            print(
                f"- {equipamento.numero} ({equipamento.marca})"
            )


    samsung = Equipamento.query.filter_by(
        marca="Samsung",
        status="Disponivel"
    ).order_by(Equipamento.numero).all()

    positivo = Equipamento.query.filter_by(
        marca="Positivo",
        status="Disponivel"
    ).order_by(Equipamento.numero).all()

    multilaser = Equipamento.query.filter_by(
        marca="Multilaser",
        status="Disponivel"
    ).order_by(Equipamento.numero).all()

    return render_template(
        "emprestimos.html",
        samsung=samsung,
        positivo=positivo,
        multilaser=multilaser
    )

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)