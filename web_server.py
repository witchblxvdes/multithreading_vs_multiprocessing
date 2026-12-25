from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class MessageHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        """Respond to an HTTP GET request with a text message."""
        message = "Hello! The server is running."
        body = message.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        """Print a short request log."""
        print(f"{self.address_string()} - {format % args}")


def run_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Start a multithreaded HTTP server."""
    server = ThreadingHTTPServer((host, port), MessageHandler)
    print(f"Server is running at http://{host}:{port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
