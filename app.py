import os
import platform
import getpass
from datetime import datetime, timezone

from flask import Flask, jsonify, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


def get_container_id():
    try:
        with open("/etc/hostname") as f:
            return f.read().strip()
    except FileNotFoundError:
        return os.environ.get("HOSTNAME", "unknown")


@app.route("/")
def root():
    return jsonify(
        message="Python Test App",
        timestamp=datetime.now(timezone.utc).isoformat(),
        python_version=platform.python_version(),
        platform=platform.platform(),
        container_id=get_container_id(),
        environment=os.environ.get("FLASK_ENV", "production"),
    )


@app.route("/health")
def health():
    return jsonify(status="healthy", timestamp=datetime.now(timezone.utc).isoformat())


@app.route("/info")
def info():
    return jsonify(
        python_version=platform.python_version(),
        platform=platform.platform(),
        architecture=platform.machine(),
        processor=platform.processor() or "unknown",
        hostname=platform.node(),
        working_directory=os.getcwd(),
        user=getpass.getuser(),
    )


@app.route("/multiply/<int:a>/<int:b>", strict_slashes=False)
def multiply(a, b):
    """Умножение двух чисел"""
    return jsonify(result=a * b), 200


@app.route("/divide/<int:a>/<int:b>", strict_slashes=False)
def divide(a, b):
    """Деление двух чисел"""
    return jsonify(result=a / b), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
