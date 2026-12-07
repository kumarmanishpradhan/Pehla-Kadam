"""HTTP interface for searching the job feed."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import json

from jobfeed.feed import load, search

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class JobFeedHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            return super().do_GET()

        params = parse_qs(request.query)
        fresher_only = params.get("fresher_only", ["true"])[0].casefold() not in {
            "false",
            "0",
            "no",
        }
        results = search(
            load(),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
            fresher_only=fresher_only,
        )
        response = json.dumps(results).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


if __name__ == "__main__":
    print("Serving job feed at http://localhost:8000")
    ThreadingHTTPServer(("0.0.0.0", 8000), JobFeedHandler).serve_forever()
