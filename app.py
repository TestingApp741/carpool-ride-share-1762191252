from flask import Flask, jsonify, send_from_directory, request
from pathlib import Path
import os

app = Flask(__name__)

@app.route("/")
def serve_smoke_test():
    base_dir = Path(__file__).resolve().parent
    return send_from_directory(base_dir, "test_index.html")

@app.route("/api/health")
def health_check():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    host = os.getenv("CARPOOL_APP_HOST", "localhost")
    port = int(os.getenv("CARPOOL_APP_PORT", 7182))
    app.run(host=host, port=port)