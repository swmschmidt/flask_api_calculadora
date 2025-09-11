from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/api/somar/<float:arg1>/<float:arg2>")
def calcular(arg1, arg2):
    resultado = arg1 + arg2

    return jsonify({
        "operacao": "somar",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200

@app.get("/api/subtrair/<float:arg1>/<float:arg2>")
def subtrair(arg1, arg2):
    resultado = arg1 - arg2

    return jsonify({
        "operacao": "subtrair",
        "a": arg1,
        "b": arg2,
        "resultado": resultado
    }), 200