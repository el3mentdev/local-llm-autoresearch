"""Generate a standalone, offline HTML report from one or more suite TSVs."""
import csv
import html
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def report(paths):
    yield """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local LLM · Decode results</title>
<style>body{margin:5% auto;padding:0 15px;max-width:900px;color:#182f39;font:16px system-ui}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
td,th{padding:9px 5px;border-bottom:1px solid #d8e3e6;text-align:right}
td:first-child,th:first-child{text-align:left}section{overflow:auto}
meter{accent-color:#03755c;width:110px;margin-right:9px}h2{margin-top:40px}
p{color:#47636c}summary{cursor:pointer}</style><h1>Sampled coding decode</h1>
<p>12 prompts per repetition · single stream · prefill excluded. Bars show mean aggregate
tokens/s within each section. Compare matched settings and nearby references.</p>"""
    groups = defaultdict(lambda: defaultdict(list))
    for path in paths:
        with path.open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                key = (path.stem, r["temp"], r["top_k"], r.get("limit", "500"))
                groups[key][r["arm"]].append(float(r["agg_tps"]))
    for (name, temp, k, limit), arms in groups.items():
        title = f"{name} · temperature {temp} · top-k {k} · limit {limit}"
        yield f"<h2>{html.escape(title)}</h2><section><table><tr><th>Configuration</th><th>Mean tok/s</th><th>Reps</th><th>Range</th></tr>"
        maximum = max(max(values) for values in arms.values())
        for label, values in sorted(arms.items(), key=lambda item: -statistics.mean(item[1])):
            avg = statistics.mean(values)
            yield (f"<tr><td><details><summary>{html.escape(label)}</summary>{', '.join(map(str, values))}</details></td>"
                   f'<td><meter max="{maximum}" value="{avg}"></meter>{avg:.1f}</td>'
                   f"<td>{len(values)}</td><td>{min(values):.1f}–{max(values):.1f}</td></tr>")
        yield "</table></section>"
    yield "</html>"


if __name__ == "__main__":
    paths = list(map(Path, sys.argv[1:])) or sorted(Path("data").glob("*.tsv"))
    print("\n".join(report(paths)))
