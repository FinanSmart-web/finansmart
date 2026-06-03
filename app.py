import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

puntos = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/aprender")
def aprender():
    return render_template("aprender.html")

@app.route("/basico")
def basico():
    return render_template("basico.html")

@app.route("/intermedio")
def intermedio():
    return render_template("intermedio.html")

@app.route("/avanzado")
def avanzado():
    return render_template("avanzado.html")

@app.route("/finanzas", methods=["GET", "POST"])
def finanzas():

    if request.method == "POST":

        categoria = request.form.get("categoria")
        monto = request.form.get("monto")

        if categoria and monto:

            conn = sqlite3.connect("finansmart.db")
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO gastos(categoria,monto) VALUES(?,?)",
                (categoria, monto)
            )

            conn.commit()
            conn.close()

    return render_template("finanzas.html")

@app.route("/simulador")
def simulador():
    return render_template("simulador.html")

@app.route("/juegos")
def juegos():
    return render_template("juegos.html")

if __name__ == "__main__":
    app.run(debug=True)