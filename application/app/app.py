
from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = "Production DevOps Platform"
APP_VERSION = "1.1.0"


@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to our DevOps CI/CD project!!!",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/version")
def version():
    return jsonify({
        "version": APP_VERSION
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
