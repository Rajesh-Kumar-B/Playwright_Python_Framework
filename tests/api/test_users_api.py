from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from framework.api_client import ApiClient
from framework.assertions import ApiAssertions


class UsersHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/api/users/2":
            self.send_response(404)
            self.end_headers()
            return

        body = json.dumps({"data": {"id": 2, "email": "janet.weaver@example.com"}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        return


@pytest.fixture()
def local_api_client():
    server = HTTPServer(("127.0.0.1", 0), UsersHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    host, port = server.server_address
    yield ApiClient(f"http://{host}:{port}")

    server.shutdown()
    thread.join(timeout=5)


@pytest.mark.api
@pytest.mark.smoke
def test_get_user(local_api_client):
    response = local_api_client.get("/api/users/2")
    ApiAssertions.status_code(response.status_code, 200)
    assert response.json()["data"]["id"] == 2
