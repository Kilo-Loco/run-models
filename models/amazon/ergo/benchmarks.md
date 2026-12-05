### Speed

Standardized method (same definitions as Artificial Analysis and vLLM/SGLang `bench_serving`): streaming chat completions, one request at a time, one warm-up excluded, output speed = (output tokens - 1) / (last token time - first token time), 5 prompts x 3 runs, `max_tokens` 1500. The client ran inside the pod, so Runpod's proxy is not in the timing.

| Card | Template engine | Median tok/s | p10-p90 | Median TTFT |
|---|---|---|---|---|
| 4x B300 | SGLang, MXFP4, 1M context | 125.5 | 125.2-125.5 | 0.023 s |

### Context

Needle-in-a-haystack run inside the pod: 740,090 tokens found in 49 s; 839,630 tokens (80% of the 1M window) found in 43.5 s.

### 8x B300

Tested 2026-12-05 on one 8x B300 pod, SGLang `lmsysorg/sglang:ergo`, TP8 / EP8, `--moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4`, `--mem-fraction-static 0.75`. The final checks ran on a pod booted from a private copy of the template. The public template was then created with the same image, command, ports, disk and env; it has not been booted itself. These are quick checks, not the standardized method above, so they are not comparable to the 4x B300 row.

- **Single request:** about 143 tok/s (1,200 output tokens, two runs, 8.4 s each, client inside the pod; on the first boot and again on the saved-template boot).
- **KV pool:** 15,036,224 tokens, about 14x the 1M-token window.
- **Needle in a haystack:** 839,630 tokens (80% of 1M) found in 47.9 s on the saved-template boot (cold prefix cache). An earlier run on the same config found it in 29.4 s after a 740,090-token run had warmed the cache.
- **Aggregate output tok/s by concurrent requests** (800 output tokens each, `ignore_eos`, one run per level, client inside the pod):

| Concurrent requests | Low Latency (`none` + `flashinfer_mxfp4`) | MegaMoE (`--moe-a2a-backend megamoe`) |
|---|---|---|
| 1 | 144.6 | 119.5 |
| 8 | 776.4 | 758.5 |
| 32 | 2,144.3 | 2,108.8 |
| 64 | 3,983.5 | 3,933.9 |

Low Latency was faster at every level, so it is the one in the template. The cookbook's three `SGLANG_ERGO_FUSE_*` env vars were tried on the Low Latency config and gave no change in single-request speed (about 142 tok/s), so they are left out. B200 and the 16-GPU recipes were not tested.

### Agentic one-shot tasks

28 OpenCode 2.4.3 runs (Dec 1-2, 2026) of creative, coding and office tasks against the pod, one request at a time. Every run passed on its first answer; the chart and images below are from those runs.
