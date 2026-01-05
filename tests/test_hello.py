import threading
import time
import requests
from werkzeug.serving import make_server
from flask_server import create_app


def test_hello_world():
    app = create_app()
    client = app.test_client()

    response = client.get("/hello_world")

    assert response.status_code == 200
    assert response.json == {"hello": "world"}


def test_hello_world_with_requests():
    """Test hello_world endpoint using requests library."""
    app = create_app()
    
    # Start the Flask server in a separate thread using Werkzeug's test server
    server = make_server("127.0.0.1", 5001, app, threaded=True)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    
    # Wait for server to start
    time.sleep(0.5)
    
    try:
        # Make request using requests library
        response = requests.get("http://127.0.0.1:5001/hello_world")
        
        # Verify the response
        assert response.status_code == 200
        assert response.json() == {"hello": "world"}
    finally:
        # Shutdown the server
        server.shutdown()

def test_misc():
    assert 1 ==1
