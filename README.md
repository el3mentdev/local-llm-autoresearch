# Local LLM Autoresearch

A small Python toolkit for testing inference settings on your own hardware. Send the same sampled coding prompts to each configuration, check tool calls and long-input retrieval, then compare speed against a repeated baseline.

**319 saved benchmark repetitions across 143 labeled configurations.** Explore the data offline with Python 3.10+ and a browser. The toolkit uses only the standard library.

```bash
git clone https://github.com/el3mentdev/local-llm-autoresearch.git
cd local-llm-autoresearch
python3 report.py > report.html
```

Open `report.html` and expand any row to inspect its repetitions.

| Hardware and model | Repetitions | Data | Configuration notes |
|---|---:|---|---|
| RTX 4090 · Qwen4-35B-A3B | 22 | [TSV](data/qwen4.tsv) | [Qwen Fast](https://github.com/el3mentdev/qwen-fast/tree/main/results) |
| RTX 4090 · Qwen3.8-27B | 206 | [TSV](data/rtx4090.tsv) | [86 labels](data/rtx4090-configs.md) |
| M5 Max · Qwen3.8-Flash-Next | 91 | [TSV](data/m5-max.tsv) | [46 labels](data/m5-max-configs.md) |

Labels include repeated controls. Hardware, models, prompts, sampling, temperature and server versions all affect results. Compare nearby controls on the same machine.

## Measure an endpoint

Start an OpenAI-compatible server with streaming chat completions and completion-token usage. For NVIDIA launchers, see [Qwen Fast](https://github.com/el3mentdev/qwen-fast).

```bash
python3 bench.py baseline --model qwen4-35b --base http://127.0.0.1:8083/v1 --check
# Change one server setting, restart and wait for readiness.
python3 bench.py candidate --model qwen4-35b --base http://127.0.0.1:8083/v1 --check
# Restore the original settings and repeat.
python3 bench.py repeat --model qwen4-35b --base http://127.0.0.1:8083/v1 --check
python3 compare.py runs/baseline runs/candidate runs/repeat
python3 report.py runs/*/suite.tsv > report.html
```

Each run creates a new folder below `runs/`. Use a fresh label each time. The client stores counters, times, seeds and short output digests. It discards generated text. Use a trusted endpoint that accepts unauthenticated requests. Some servers ignore sampling extensions or seed fields. Verify backend settings before comparing results.

### Automate a sweep

For endpoints already running on separate ports, edit a local copy of [example.json](example.json) and run the whole sequence.

```bash
cp example.json plan.json
# Edit plan.json with your endpoints and model identifiers.
python3 sweep.py plan.json --reps 2
```

The first entry is the reference. The sweep visits each endpoint sequentially and repeats the reference at the end. Avoid loading multiple weight sets on a single memory-constrained GPU. Use the individual commands when swapping servers on one card.

## What the numbers mean

- **Decode speed** uses the [same 12 prompts](prompts.py) for each repetition. The default is 500 tokens, low reasoning effort, temperature 1, top-p 0.95 and top-k 20. Seeds start at 1000, 2000 and so on. Each request runs alone.
- **Aggregate tokens/s** divides the sum of completion tokens less one per request by the sum of first-to-last streamed text intervals. Reasoning counts. This estimates decode throughput when servers stream text promptly. Chunk buffering can distort it.
- **Time to first token** measures wall time from request start to the first text or reasoning chunk. It is separate from decode. `cache_prompt=false` requests a cold prompt where supported. Backend prefix reuse can still affect timing.
- **Draft acceptance** uses engine counters when available. Older TSVs use zero for missing counters. New runs leave this field empty when there are no reported drafts.
- **Smoke checks** request a weather tool call without executing it and retrieve eight key-value pairs from synthetic source code. Increase `--lines` to stress context. Lines and tokens differ.

## Keep or discard

The comparison holds candidates with missing or failed checks. If reference speed shifts by more than 3%, repeat the experiment. Otherwise a candidate must beat the average reference by at least 3% to advance. For manual comparisons, supply the third reference directory to enable drift detection.

Before adopting a change, test coding correctness independently. The historical protocol used 50 HumanEval+ and 50 MBPP+ tasks from [EvalPlus](https://github.com/evalplus/evalplus) at seeds 42, 101 and 202. Those runs are separate from this smoke suite. The toolkit never executes model-generated code.

A useful example came from the M5 Max. A relaxed MTP setting reached 103.2 tok/s while the nearby exact references ranged from 84.6 to 93.1. The relaxed setting passed 263/300 coding trials against 268/300 for the reference. Retaining the exact default kept that tradeoff explicit.

## Development

```bash
python3 -m unittest -v
```

When contributing measurements, include the engine revision, quantization, GPU placement, power conditions and a control repeat. Share aggregate rows only after reviewing labels. Keep endpoints, logs and private prompts out of commits.
