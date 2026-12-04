<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Amazon Ergo

*Amazon* · Text

Amazon's open-weights 1.1T-parameter MoE (55B active, MXFP4) with a native 1M-token context, served with SGLang on 4x B300.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=wh929lmdse)

| | |
|---|---|
| **Hugging Face** | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) |
| **Size** | 1.1T total / 55B active (MoE), MXFP4, 1M context |
| **Min GPU** | 4x B300 (Blackwell, host with CUDA 13.0+) |
| **Last tested** | 2026-12-01 |
| **Headline** | 125.5 tok/s median on 4x B300 (SGLang, one request at a time). Needle test passed at 839,630 tokens. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 4x B300 | pod | 4x B300 288GB | $41.96/hr (Secure Cloud list rate, 2026-12-02) | [`wh929lmdse`](https://console.runpod.io/deploy?template=wh929lmdse) |

## Article and video

- Article: [How to Run Amazon Ergo on Runpod: Setup and Benchmarks](https://www.runpod.io/blog/how-to-run-amazon-ergo-on-runpod)

## Known limits

- Blackwell only (MXFP4 kernels need SM100+). Only 4x B300 was tested; 8x B200 was not.
- The shipped launch command is not a recipe the Ergo docs list as verified for 4x B300: the docs' 4-GPU command targets GB300 and crashed at warmup on B300. It drops DeepEP and uses the all-reduce expert-parallel path instead.
- Open by default: no API key. Anyone with the pod's proxy URL can use it.
- First boot downloads about 626 GB (about 12 minutes) and needs a 1000 GB container disk.
- Always reasons; reasoning tokens count as output.

## Benchmarks

### Speed

Standardized method (same definitions as Artificial Analysis and vLLM/SGLang `bench_serving`): streaming chat completions, one request at a time, one warm-up excluded, output speed = (output tokens - 1) / (last token time - first token time), 5 prompts x 3 runs, `max_tokens` 1500. The client ran inside the pod, so Runpod's proxy is not in the timing.

| Card | Template engine | Median tok/s | p10-p90 | Median TTFT |
|---|---|---|---|---|
| 4x B300 | SGLang, MXFP4, 1M context | 125.5 | 125.2-125.5 | 0.023 s |

### Context

Needle-in-a-haystack run inside the pod: 740,090 tokens found in 49 s; 839,630 tokens (80% of the 1M window) found in 43.5 s.

### Agentic one-shot tasks

28 OpenCode 2.4.3 runs (Dec 1-2, 2026) of creative, coding and office tasks against the pod, one request at a time. Every run passed on its first answer; the chart and images below are from those runs.

![Speed card: 126 tok/s median on 4x B300.](benchmarks/ergo-speed-card.png)
*Speed card: 126 tok/s median on 4x B300.*

![Minutes to finish one agentic task (median of 3 runs) with OpenCode on Ergo.](benchmarks/ergo-minutes-per-task.png)
*Minutes to finish one agentic task (median of 3 runs) with OpenCode on Ergo.*

![One-shot creative tasks: a six-panel lighthouse comic and a Blender neon-alley chase shot.](benchmarks/pair-creative.jpg)
*One-shot creative tasks: a six-panel lighthouse comic and a Blender neon-alley chase shot.*

![One-shot game builds.](benchmarks/pair-games.jpg)
*One-shot game builds.*

![One-shot web builds.](benchmarks/pair-web.jpg)
*One-shot web builds.*

![One-shot browser arcade game.](benchmarks/pair-arcade-car.jpg)
*One-shot browser arcade game.*

[Back to all models](../../../README.md)
