from flask import Flask, render_template, request
from services import alfabetos, cadenas, lenguajes

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# ----- RUTAS DE ALFABETOS -----
@app.route("/alfabetos", methods=["GET", "POST"])
def page_alfabetos():
    resultado = None
    if request.method == "POST":
        lista_a = request.form.get("lista_a").split(",")
        lista_b = request.form.get("lista_b").split(",")
        operacion = request.form.get("operacion")

        if operacion == "pertenencia":
            resultado = alfabetos.pertenencia(lista_a, lista_b)
        elif operacion == "union":
            resultado = alfabetos.union(lista_a, lista_b)
        elif operacion == "interseccion":
            resultado = alfabetos.interseccion(lista_a, lista_b)
        elif operacion == "complemento":
            resultado = alfabetos.complemento(lista_a, lista_b)
        elif operacion == "diferencia_absoluta":
            resultado = alfabetos.diferencia_absoluta(lista_a, lista_b)
        elif operacion == "diferencia_simetrica":
            resultado = alfabetos.diferencia_simetrica(lista_a, lista_b)

    return render_template("alfabetos.html", resultado=resultado)

# ----- RUTAS DE CADENAS -----
@app.route("/cadenas", methods=["GET", "POST"])
def page_cadenas():
    resultado = None
    if request.method == "POST":
        cadena_a = request.form.get("cadena_a", "")
        cadena_b = request.form.get("cadena_b", "")
        operacion = request.form.get("operacion")

        if operacion == "longitud":
            resultado = cadenas.longitud(cadena_a)
        elif operacion == "concatenacion":
            resultado = cadenas.concatenacion(cadena_a, cadena_b)
        elif operacion == "potenciacion":
            n = int(request.form.get("n", 1))
            resultado = cadenas.potenciacion(cadena_a, n)
        elif operacion == "reflexion":
            resultado = cadenas.reflexion_cadena(cadena_a)

    return render_template("cadenas.html", resultado=resultado)

# ----- RUTAS DE LENGUAJES -----
@app.route("/lenguajes", methods=["GET", "POST"])
def page_lenguajes():
    resultado = None
    if request.method == "POST":
        lista_a = request.form.get("lista_a", "").split(",") if request.form.get("lista_a") else []
        lista_b = request.form.get("lista_b", "").split(",") if request.form.get("lista_b") else []
        operacion = request.form.get("operacion")
        n = int(request.form.get("n", 2))
        m = int(request.form.get("m", 3))

        if operacion == "concatenacion":
            resultado = lenguajes.concatenacion_lenguajes(lista_a, lista_b)
        elif operacion == "potencia":
            resultado = lenguajes.potencia_lenguaje(lista_a, n)
        elif operacion == "reflexion":
            resultado = lenguajes.reflexion_lenguaje(lista_a)
        elif operacion == "union":
            resultado = lenguajes.union_lenguajes(lista_a, lista_b)
        elif operacion == "resta":
            resultado = lenguajes.resta_lenguajes(lista_a, lista_b)
        elif operacion == "kleene":
            resultado = lenguajes.clausula_kleene(lista_a, m)
        elif operacion == "positiva":
            resultado = lenguajes.clausula_positiva(lista_a, m)

    return render_template("lenguajes.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
