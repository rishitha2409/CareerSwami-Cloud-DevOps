import logging
import os
import time
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger("status-service")

VERSION = os.getenv("APP_VERSION", "1.0.0")
DEPENDENCY_PATH = Path(os.getenv("DEPENDENCY_PATH", "dependency.txt"))
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "5000"))


@app.get("/")
def home():
    dependency_ok = DEPENDENCY_PATH.is_file()
    status = "Ready" if dependency_ok else "Not ready"
    return f"""
    <!doctype html>
    <html>
      <head><title>Status Service</title></head>
      <body>
        <h1>Status Service</h1>
        <p>Version: {VERSION}</p>
        <p>Service health: Running</p>
        <p>Dependency: {status}</p>
        <p><a href="/health">Health check</a> |
           <a href="/ready">Readiness check</a></p>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return jsonify({"status": "ok", "version": VERSION}), 200


@app.get("/ready")
def ready():
    started = time.perf_counter()
    dependency_ok = DEPENDENCY_PATH.is_file()
    duration_ms = round((time.perf_counter() - started) * 1000, 2)

    if dependency_ok:
        outcome = "ready"
        response = {"ready": True, "dependency": "ok"}
        status_code = 200
    else:
        outcome = "not_ready"
        response = {"ready": False, "dependency": "unreachable"}
        status_code = 503

    # Log outcome and duration, but never the dependency path.
    logger.info(
        "event=readiness_check outcome=%s duration_ms=%s",
        outcome, duration_ms
    )
    return jsonify(response), status_code


if __name__ == "__main__":
    app.run(host=HOST, port=PORT)
