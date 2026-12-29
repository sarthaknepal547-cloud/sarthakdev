"""Prove the model-fallback path in llm.py without touching the internet.

A local HTTP server pretends to be an OpenAI-compatible endpoint:
  /chat/completions answers 404 for the first model id and 200 for the second.
The client must walk the `models:` list, then return the text.
"""
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm  # noqa: E402

GOOD = "second-model"


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        model = body.get("model", "")
        if model != GOOD:
            payload = json.dumps({"error": {"code": 404, "message": f"models/{model} is not found"}}).encode()
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return
        payload = json.dumps({"choices": [{"message": {"content": "ok from " + model}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *a):
        pass


def main():
    srv = HTTPServer(("127.0.0.1", 0), Handler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    os.environ["GEMINI_API_KEY"] = "test-key"
    cfg = {"order": ["gemini"], "providers": [{
        "name": "gemini",
        "base_url": f"http://127.0.0.1:{port}",
        "model": "retired-model",
        "models": ["retired-model", GOOD],
        "gap": 0,
    }]}

    out = llm.complete("system", "user", 100, cfg)
    ok = out == "ok from " + GOOD
    print("reply:", out)
    print("PASS: walked the models list" if ok else "FAIL: did not fall back")
    srv.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
