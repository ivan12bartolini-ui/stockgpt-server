from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)
WEBHOOK_URL = os.getenv("WEBHOOK_URL")

@app.route("/", methods=["POST"])
def handle_stock():
    data = request.json
    if not data:
        return jsonify({"error": "No data received"}), 400

    if not WEBHOOK_URL:
        return jsonify({"error": "WEBHOOK_URL not configured"}), 500

    try:
        response = requests.post(WEBHOOK_URL, json=data)
        return jsonify({"status": "sent", "webhook_response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def home():
    return "Servidor stockgpt activo", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

