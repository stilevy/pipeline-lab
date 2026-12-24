import os

from flask import Flask, jsonify

APP_VERSION = os.environ.get("APP_VERSION", "dev")

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        service="demo-app",
        version=APP_VERSION,
        message="New release"
    )


@app.get("/health")
def health():
    #if os.getenv("SMOKE_FORCE_FAIL") == "1":
    #    return {"status": "error"}, 500

    return jsonify(status="ok")
