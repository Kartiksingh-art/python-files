"""Launch the offline interactive Chess Academy web UI in the default browser."""

from __future__ import annotations

import functools
import http.server
import pathlib
import socketserver
import threading
import webbrowser


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serve files from the workspace directory without noisy request logs."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        pass


def main() -> None:
    root_dir = pathlib.Path(__file__).resolve().parent
    handler = functools.partial(QuietHandler, directory=str(root_dir))

    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        url = f"http://127.0.0.1:{port}/chess_learner.html"
        print(f"Chess Academy UI running at {url}")
        print("Press Ctrl+C to stop the server.")

        threading.Timer(0.25, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
