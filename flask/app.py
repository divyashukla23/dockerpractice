# app.py
from flask import Flask, jsonify, request
import os
import time

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello from Flask in Docker! 🚀</h1>"

@app.route("/api/ping")
def ping():
    return jsonify({"pong": True, "time": time.time()})

@app.route("/api/echo", methods=["POST"])
def echo():
    data = request.get_json(silent=True) or {}
    return jsonify({"you_sent": data})

@app.route("/healthz")
def health():
    # simple health endpoint
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
