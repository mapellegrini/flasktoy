# Flask Hello

Minimal Flask web server with pytest support.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]


## To run the flask server, run this in the top level directory
python -m flasktoy.flask_server.app


## To see available tools to run via CLI
flasktoy --help