"""Exercise the CLI against a local synthetic chat server without a model."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest


class Fixture(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.send_response(200)
        self.end_headers()
        if body["stream"]:
            for text in ["one", " two"]:
                data = {"choices": [{"delta": {"content": text}}]}
                self.wfile.write(("data: " + json.dumps(data) + "\n\n").encode())
            self.wfile.write(b'data: {"usage":{"completion_tokens":2}}\n\ndata: [DONE]\n\n')
            return
        if "tools" in body:
            function = {"name": "weather", "arguments": '{"city":"Oslo"}'}
            message = {"tool_calls": [{"function": function}]}
        else:
            message = {"content": body["messages"][0]["content"]}
        self.wfile.write(json.dumps({"choices": [{"message": message}]}).encode())


class Sweep(unittest.TestCase):
    def test_cli(self):
        with HTTPServer(("127.0.0.1", 0), Fixture) as server, tempfile.TemporaryDirectory() as tmp:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                root = Path(tmp)
                for name in ["bench.py", "compare.py", "prompts.py", "sweep.py"]:
                    shutil.copy(Path(__file__).with_name(name), root)
                plan = [{"arm": arm, "model": "test", "base": f"http://127.0.0.1:{server.server_port}/v1"}
                        for arm in ["control", "trial"]]
                (root / "plan.json").write_text(json.dumps(plan))
                result = subprocess.run([sys.executable, "sweep.py", "plan.json", "--reps", "1"],
                                        cwd=root, capture_output=True, text=True, timeout=20)
                self.assertEqual(result.returncode, 0, result.stderr)
                for arm in ["control", "trial", "control-repeat"]:
                    folder = root / "runs" / arm
                    self.assertEqual(len((folder / "metrics.jsonl").read_text().splitlines()), 12)
                    self.assertEqual(json.loads((folder / "checks.json").read_text())["retrieved"], 8)
            finally:
                server.shutdown()
                thread.join()
