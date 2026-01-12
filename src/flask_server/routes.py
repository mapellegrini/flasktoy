import json
from flask import Flask, Response


def register_routes(app: Flask) -> None:

    @app.route("/hello_world", methods=["GET"])
    def hello_world():
        data = {"hello": "world"}
        return Response(json.dumps(data), mimetype="application/json"), 200
