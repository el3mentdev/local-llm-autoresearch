"""Benchmark a streaming chat API with a fixed suite of sampled coding prompts."""
import argparse
import csv
import hashlib
import json
import random
import re
import statistics
import time
import urllib.request
from pathlib import Path

from prompts import PROMPTS


def request(base, body):
    req = urllib.request.Request(base.rstrip("/") + "/chat/completions",
                                 json.dumps(body).encode(), {"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=600)


def stream(lines, started, clock=time.perf_counter):
    first = last = None
    count = 0
    timings = {}
    output = hashlib.sha256()
    for raw in lines:
        line = raw.decode().strip()
        if not line.startswith("data:"):
            continue
        payload = line[5:].strip()
        if payload == "[DONE]":
            break
        if not payload:
            continue
        event = json.loads(payload)
        if event.get("error"):
            raise ValueError("server reported a stream error")
        count = (event.get("usage") or {}).get("completion_tokens") or count
        timings.update(event.get("timings") or {})
        for choice in event.get("choices", []):
            delta = choice.get("delta") or {}
            text = (delta.get("reasoning_content") or delta.get("reasoning") or "") + (delta.get("content") or "")
            if text:
                last = clock()
                if first is None:
                    first = last
                output.update(text.encode())
    if first is None or last <= first or count < 2:
        raise ValueError("need multiple streamed text chunks and usage.completion_tokens")
    return dict(tokens=count-1, seconds=last-first, ttft=first-started,
                draft=timings.get("draft_n") or 0, accepted=timings.get("draft_n_accepted") or 0,
                digest=output.hexdigest()[:16])


def run(base, model, prompt, seed, temp, limit):
    body = dict(model=model, messages=[dict(role="user", content=prompt)],
                max_tokens=limit, temperature=temp, top_p=0.95, top_k=20, seed=seed,
                reasoning_effort="low", stream=True, stream_options={"include_usage": True},
                cache_prompt=False)
    start = time.perf_counter()
    with request(base, body) as response:
        return stream(response, start)


def check(base, model, lines):
    """Check structured tool selection and retrieval without executing a tool."""
    def ask(prompt, **extra):
        body = dict(model=model, messages=[dict(role="user", content=prompt)],
                    temperature=0, max_tokens=1200, reasoning_effort="low", stream=False, **extra)
        with request(base, body) as response:
            return json.load(response)["choices"][0]["message"]

    schema = dict(name="weather", description="Get weather for a city",
                  parameters=dict(type="object", properties={"city": {"type": "string"}}, required=["city"]))
    msg = ask("Call weather for Oslo. Use only the city name.", tools=[dict(type="function", function=schema)])
    calls = msg.get("tool_calls") or []
    tool_ok = False
    if len(calls) == 1:
        fn = calls[0]["function"]
        try:
            tool_ok = fn["name"] == "weather" and json.loads(fn["arguments"]) == {"city": "Oslo"}
        except (KeyError, TypeError, ValueError):
            pass
    rng = random.Random(27)
    keys = {f"module{i}": rng.randrange(100000, 1000000) for i in range(8)}
    corpus = [f"const item{i} = {i};" for i in range(lines)]
    for i, (name, value) in enumerate(keys.items()):
        corpus.insert((2*i+1)*lines//16 + i, f"// {name}: {value}")
    answer = ask("\n".join(corpus) + "\nList each module and its number as moduleN: number.")["content"] or ""
    hits = sum(bool(re.search(rf"\b{name}\W+{value}\b", answer)) for name, value in keys.items())
    return dict(tool_ok=tool_ok, retrieved=hits, lines=lines)


def aggregate(rows):
    tokens = sum(r["tokens"] for r in rows)
    draft = sum(r["draft"] for r in rows)
    rates = [r["tokens"]/r["seconds"] for r in rows]
    return dict(agg_tps=round(tokens/sum(r["seconds"] for r in rows), 2),
                median_tps=round(statistics.median(rates), 2), min=round(min(rates), 2),
                max=round(max(rates), 2), accept=round(sum(r["accepted"] for r in rows)/draft, 4)
                if draft else "", tokens=tokens, median_ttft=round(statistics.median(r["ttft"] for r in rows), 4))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("arm", help="Unique public label for this configuration")
    p.add_argument("--base", default="http://127.0.0.1:8080/v1")
    p.add_argument("--model", required=True)
    p.add_argument("--reps", type=int, default=2)
    p.add_argument("--temp", type=float, default=1.0)
    p.add_argument("--max-tokens", type=int, default=500)
    p.add_argument("--check", action="store_true", help="Also test one tool call and eight retrieval keys")
    p.add_argument("--lines", type=int, default=1000, help="Synthetic lines for retrieval")
    a = p.parse_args()
    if not re.fullmatch("[a-zA-Z0-9_-]+", a.arm) or a.reps < 1 or a.max_tokens < 2 or a.lines < 16:
        p.error("Use a simple arm label, positive reps, >=2 tokens and >=16 lines")
    root = Path("runs") / a.arm
    root.mkdir(parents=True, exist_ok=False)
    with (root / "suite.tsv").open("w") as table, (root / "metrics.jsonl").open("w") as metrics:
        for rep in range(a.reps):
            rows = []
            for i, prompt in enumerate(PROMPTS):
                seed = 1000*(rep+1) + i
                row = run(a.base, a.model, prompt, seed, a.temp, a.max_tokens)
                print(json.dumps(dict(seed=seed, **row)), file=metrics, flush=True)
                rows.append(row)
            result = dict(arm=a.arm, temp=a.temp, top_k=20, rep=rep, **aggregate(rows), limit=a.max_tokens)
            if rep == 0:
                writer = csv.DictWriter(table, fieldnames=result, delimiter="\t", lineterminator="\n")
                writer.writeheader()
            writer.writerow(result)
            table.flush()
            print(result, flush=True)
    if a.check:
        scores = check(a.base, a.model, a.lines)
        (root / "checks.json").write_text(json.dumps(scores, indent=2) + "\n")
        print(scores)
        if not scores["tool_ok"] or scores["retrieved"] != 8:
            raise SystemExit("Quality smoke check failed")


if __name__ == "__main__":
    main()
