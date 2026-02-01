import json
from flask import Flask, Response

from flasktoy.tools.status.uptime import get_uptime
from flasktoy.tools.status.load import get_cpu_usage_now


def register_routes(app: Flask) -> None:

    @app.route("/hello_world", methods=["GET"])
    def hello_world():
        data = {"hello": "world"}
        return Response(json.dumps(data), mimetype="application/json"), 200

    @app.route("/uptime", methods=["GET"])
    def uptime():
        data = {"uptime": get_uptime()}
        return Response(json.dumps(data), mimetype="application/json"), 200

    @app.route("/cpu-usage", methods=["GET"])
    def cpu_usage():
        data = {"uptime": get_cpu_usage_now()}
        return Response(json.dumps(data), mimetype="application/json"), 200
