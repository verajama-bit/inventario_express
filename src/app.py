from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Arroz", "stock": 25},
    {"id": 2, "name": "Aceite", "stock": 10},
]


@app.route("/")
def home():
    return "<h1>Inventario Express</h1><p>Consulta /health y /products</p>"


@app.route("/health")
def health():
    return jsonify({"status": "ok", "message": "Sistema de inventario activo"})


@app.route("/products")
def products():
    return jsonify(PRODUCTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
