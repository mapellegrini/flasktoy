from flask import Flask, jsonify


def register_routes(app: Flask) -> None:

    @app.route("/hello_world", methods=["GET"])
    def hello_world():
        return jsonify(hello="world"), 200
