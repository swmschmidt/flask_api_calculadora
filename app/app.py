from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/api/somar/<arg1>/<arg2>")
def calcular(arg1, arg2):
    arg1 = float(arg1)
    arg2 = float(arg2)
    resultado = arg1 + arg2

    return jsonify({
        "operacao": "somar",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200

@app.get("/api/subtrair/<arg1>/<arg2>")
def subtrair(arg1, arg2):
    arg1 = float(arg1)
    arg2 = float(arg2)
    resultado = arg1 - arg2

    return jsonify({
        "operacao": "subtrair",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200

@app.get("/api/dividir/<arg1>/<arg2>")
def dividir(arg1, arg2):
    arg1 = float(arg1)
    arg2 = float(arg2)
    if arg2 == 0:
        return jsonify({
            "erro": "Divisão por zero não é permitida"
        }), 400
    resultado = arg1 / arg2

    return jsonify({
        "operacao": "dividir",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200

@app.get("/api/multiplicar/<arg1>/<arg2>")
def multiplicar(arg1, arg2):
    arg1 = float(arg1)
    arg2 = float(arg2)
    resultado = arg1 * arg2

    return jsonify({
        "operacao": "multiplicar",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200
