import os
import requests

from flask import Flask

app = Flask(__name__)

CHAO_URL = os.getenv("CHAO_URL", "http://localhost:8001")


@app.route("/hola", methods=["GET"])
def hola():

    try:
        response = requests.get(
            f"{CHAO_URL.rstrip('/')}/chao",
            timeout=5
        )

        response.raise_for_status()

        return f"hola > {response.text}", 200

    except requests.exceptions.RequestException:
        app.logger.exception("Error al comunicarse con ms-chao")

        return "Error de comunicacion", 503

@app.route("/live", methods=["GET"])
def liveness():

    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)