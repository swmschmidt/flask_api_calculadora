from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/api/calculadora")
def calcular():
    try:
        a = float(request.args.get("a", "0"))
        b = float(request.args.get("b", "0"))
    except ValueError:
        return jsonify({"erro": "Parâmetros 'a' e 'b' devem ser números."}), 400

    resultado = a + b

    return jsonify({
        "operacao": "somar",
        "a": a,
        "b": b,
        "resultado": resultado
    }), 200
