### Speed

Standardized method (same definitions as Artificial Analysis and vLLM/SGLang `bench_serving`), tested 2026-12-03: streaming chat completions, one request at a time, one warm-up excluded, output speed = (output tokens - 1) / (last token time - first token time), 5 prompts x 3 runs, `max_tokens` 1500. The client ran inside each pod, so Runpod's proxy is not in the timing. Each pod booted from the public template. Reasoning tokens count as output. Server and client token counts agreed (ratio 1.0) on every card.

| Card | Template engine | Median tok/s | p10-p90 | Median TTFT | Code / prose median |
|---|---|---|---|---|---|
| H100 SXM 80GB | vLLM, FP8, 1M context | 303.8 | 270.7-338.1 | 0.057 s | 335.6 / 289.3 |
| RTX PRO 6000 96GB | vLLM, BF16, 800k context | 174.5 | 154.8-197.7 | 0.051 s | 194.0 / 158.3 |
| L40S 48GB | vLLM, FP8, 62k context | 115.6 | 99.6-133.7 | 0.041 s | 128.9 / 102.0 |

The speed card leads with 336 tok/s, the code-prompt median on the H100, because multi-token prediction accepts more draft tokens on predictable output. The overall median is 304.

### Finished tasks

Speed alone does not say how long you wait for a working answer, so each card also ran 10 coding tasks (duration parser, expression evaluator, interval merge, LRU cache, topological sort, minimum window substring, island count, word wrap, spiral order, next permutation) with hidden tests, once at each reasoning level: `high` (the model's default), `low` and `off`. One attempt per task, no retries, one request at a time, client inside the pod, tested 2026-12-03. Every test was first checked against a reference solution. Energy is whole-GPU board power from `nvidia-smi` (250 ms samples), integrated over each request; host power is not included. Pod cost is time per task times the card's list price per hour (2026-12-03).

| Card | Thinking | First answer passed | Median time per task | Median tokens | Median GPU energy | Median pod cost |
|---|---|---|---|---|---|---|
| H100 SXM 80GB | high | 10/10 | 2.0 s | 830 | 0.19 Wh | 0.25 cents |
| H100 SXM 80GB | low | 10/10 | 1.5 s | 565 | 0.16 Wh | 0.19 cents |
| H100 SXM 80GB | off | 9/10 | 0.6 s | 254 | 0.04 Wh | 0.08 cents |
| RTX PRO 6000 96GB | high | 10/10 | 3.4 s | 731 | 0.26 Wh | 0.25 cents |
| RTX PRO 6000 96GB | low | 9/10 | 2.0 s | 456 | 0.14 Wh | 0.15 cents |
| RTX PRO 6000 96GB | off | 10/10 | 0.9 s | 212 | 0.05 Wh | 0.07 cents |
| L40S 48GB | high | 10/10 | 5.1 s | 710 | 0.36 Wh | 0.16 cents |
| L40S 48GB | low | 10/10 | 3.4 s | 494 | 0.25 Wh | 0.10 cents |
| L40S 48GB | off | 8/10 | 1.5 s | 228 | 0.09 Wh | 0.04 cents |

Failed tasks: the expression evaluator with thinking off (L40S, H100) and at low (RTX PRO 6000), and the LRU cache with thinking off (L40S). No request ran out of tokens (limit 24,000). Ten tasks with one attempt each is a small sample: a one-task difference between cards is noise, so read the pass counts as "usually works", not as a ranking. On the H100, 3 of the 30 requests were too short to catch two power readings and are left out of its energy medians. Idle draw measured before each run: L40S 102.5 W, H100 120.7 W, RTX PRO 6000 79.3 W.

### Context

Each template's window comes from a measured limit (vLLM `--max-model-len auto` on the real card), shipped at about 90% of it, except the H100 where the full native window fits.

| Card | Measured max | Shipped | Needle test (inside the pod) |
|---|---|---|---|
| L40S 48GB | 69,632 tokens | 62,000 | code found at 52,883 tokens in 4.5 s |
| H100 SXM 80GB | 1,048,576 (native; KV holds 1,287,129) | 1,048,576 | code found at 819,353 tokens in 25.1 s |
| RTX PRO 6000 96GB | 893,248 tokens | 800,000 | code found at 678,383 tokens in 38.0 s |

Method: a secret code hidden in the middle of repeated filler text, asked for at the end, one request, run from inside the pod so Runpod's 100 s proxy limit does not apply. The L40S template needed `--max-num-seqs 32 --gpu-memory-utilization 0.98`: vLLM's default concurrency crashed at CUDA graph capture on 48 GB.

**Does it fit 24 GB?** No. The FP8 weights alone load as 37 GiB (BF16: 68 GiB), so the smallest card tested is 48 GB. A 24 GB card was not tested.

### Not tested

Output quality against a reference beyond the 10 coding tasks, image and video input, API-key behavior (the templates ship open), cards other than the three above, and the SGLang engine.
