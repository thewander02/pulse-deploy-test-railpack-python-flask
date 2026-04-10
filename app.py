import os

from flask import Flask, jsonify


app = Flask(__name__)


@app.get("/healthz")
def healthz():
    return jsonify({"ok": True, "fixture": "railpack-python-flask"})


@app.get("/")
def index():
    return "railpack-python-flask"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "3000"))
    app.run(host="0.0.0.0", port=port)
