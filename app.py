from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/guardar", methods=["POST"])
def guardar():
    nombre = request.form["nombre"]
    correo = request.form["correo"]
    celular = request.form["celular"]
    horario = request.form["horario"]
    ganado = request.form["ganado"]

    # Guarda en un archivo de texto (más fácil que SQL)
    with open("datos_guardados.txt", "a", encoding="utf-8") as f:
        f.write(f"{nombre} | {correo} | {celular} | {horario} | {ganado}\n")

    return "Datos guardados correctamente"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
