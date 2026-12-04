### Speed

Standardized method (same definitions as Artificial Analysis and vLLM/SGLang `bench_serving`): streaming chat completions, one request at a time, one warm-up excluded, output speed = (output tokens - 1) / (last token time - first token time), 5 prompts x 3 runs, `max_tokens` 1500. The client ran inside the pod, so Runpod's proxy is not in the timing.

| Card | Template engine | Median tok/s | p10-p90 | Median TTFT |
|---|---|---|---|---|
| 4x B300 | SGLang, MXFP4, 1M context | 125.5 | 125.2-125.5 | 0.023 s |

### Context

Needle-in-a-haystack run inside the pod: 740,090 tokens found in 49 s; 839,630 tokens (80% of the 1M window) found in 43.5 s.

### Agentic one-shot tasks

28 OpenCode 2.4.3 runs (Dec 1-2, 2026) of creative, coding and office tasks against the pod, one request at a time. Every run passed on its first answer; the chart and images below are from those runs.
