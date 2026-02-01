from flask import Flask
from flasktoy.flask_server.routes import register_routes


def create_app() -> Flask:
    app = Flask(__name__)
    register_routes(app)
    return app


if __name__ == "__main__":
    app = create_app()
    # 0.0.0.0 means listen on all interfaces:
    app.run(host="0.0.0.0", port=5000)
