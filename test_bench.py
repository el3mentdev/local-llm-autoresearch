import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import bench
import compare
import report


class Measurements(unittest.TestCase):
    def test_stream(self):
        lines = [b": heartbeat", b'data: {"choices":[{"delta":{"role":"assistant"}}]}',
                 b'data: {"choices":[{"delta":{"reasoning_content":"a"}}]}',
                 b'data: {"choices":[{"delta":{"content":"x"}}]}',
                 b'data: {"usage":{"completion_tokens":9},"timings":{"draft_n":8,"draft_n_accepted":4}}',
                 b"data: [DONE]"]
        row = bench.stream(lines, 1, iter([2, 4]).__next__)
        result = bench.aggregate([row])
        self.assertEqual(result["agg_tps"], 4)
        self.assertEqual(result["median_ttft"], 1)
        self.assertEqual(result["accept"], 0.5)

    def test_missing_usage(self):
        with self.assertRaises(ValueError):
            bench.stream([b'data: {"choices":[{"delta":{"content":"a"}}]}'] * 2, 0)

    def test_weighting(self):
        rows = [dict(tokens=10, seconds=s, ttft=1, draft=0, accepted=0) for s in [1, 3]]
        self.assertEqual(bench.aggregate(rows)["agg_tps"], 5)

    def test_checks(self):
        def fake(base, body):
            if "tools" in body:
                fn = dict(name="weather", arguments='{"city":"Oslo"}')
                msg = dict(tool_calls=[dict(function=fn)])
            else:
                msg = dict(content=body["messages"][0]["content"])
            return io.BytesIO(json.dumps(dict(choices=[dict(message=msg)])).encode())
        with patch.object(bench, "request", fake):
            self.assertEqual(bench.check("", "", 100), dict(tool_ok=True, retrieved=8, lines=100))

    def test_comparison(self):
        def run(tps, hits=8):
            return ([], tps, dict(lines=16, tool_ok=True, retrieved=hits))
        self.assertIn("ADVANCE", compare.verdict([run(100), run(110), run(101)]))
        self.assertIn("REPEAT", compare.verdict([run(100), run(110), run(106)]))
        self.assertIn("HOLD", compare.verdict([run(100), run(150, 7)]))
        self.assertIn("SKIP", compare.verdict([run(100), run(102)]))

    def test_data(self):
        for name, count in [("rtx4090", 206), ("m5-max", 91), ("qwen4", 22)]:
            path = Path("data", name + ".tsv")
            self.assertEqual(len(path.read_text().splitlines()), count+1)
            self.assertIn("</html>", "\n".join(report.report([path])))

    def test_escaped_labels(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "results.tsv")
            path.write_text("arm\ttemp\ttop_k\tagg_tps\n<script>\t1\t20\t15\n")
            self.assertNotIn("<script>", "\n".join(report.report([path])))
