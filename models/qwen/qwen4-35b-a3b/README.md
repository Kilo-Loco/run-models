<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Qwen4 35B A3B

*Qwen* · Text, Multimodal

Qwen's 35B MoE (3B active) with hybrid linear and sparse attention and 1M native context. vLLM serves it from 48 GB with FP8 weights; 96 GB runs the BF16 weights.

[![Deploy 48 GB (FP8)](https://img.shields.io/badge/Deploy_48_GB_%28FP8%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=668zr2pfaa) [![Deploy 80 GB (FP8)](https://img.shields.io/badge/Deploy_80_GB_%28FP8%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=ty0aq8mrke) [![Deploy 96 GB (BF16)](https://img.shields.io/badge/Deploy_96_GB_%28BF16%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=6n758xgsg2)

| | |
|---|---|
| **Hugging Face** | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Size** | 35B / 3B active (MoE), plus a 20B n-gram embedding table (57B stored). 1M native context. |
| **Min GPU** | 48 GB (L40S) with FP8 weights at 62k context. 80 GB (H100) for the full 1M context. 96 GB (RTX PRO 6000) for BF16 weights at 800k. |
| **Last tested** | 2026-12-03 |
| **Headline** | 336 tok/s on code (304 overall median) on one H100 SXM, FP8, one request at a time. The first answer passed on 10 of 10 coding tasks at the default thinking level on all three cards. 1M context on 80 GB. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 48 GB (FP8) | pod | L40S 48GB | $1.09/hr (Secure Cloud list rate, 2026-12-03) | [`668zr2pfaa`](https://console.runpod.io/deploy?template=668zr2pfaa) |
| 80 GB (FP8) | pod | H100 SXM 80GB | $4.39/hr (Secure Cloud list rate, 2026-12-03) | [`ty0aq8mrke`](https://console.runpod.io/deploy?template=ty0aq8mrke) |
| 96 GB (BF16) | pod | RTX PRO 6000 96GB | $2.69/hr (Secure Cloud list rate, 2026-12-03) | [`6n758xgsg2`](https://console.runpod.io/deploy?template=6n758xgsg2) |

## Known limits

- The 48 GB template holds 62,000 tokens of context and 32 concurrent requests. The 80 GB and 96 GB templates hold 1,048,576 and 800,000 tokens.
- Does not fit a 24 GB card: the FP8 weights alone are 37 GiB. The smallest card tested is 48 GB.
- Open by default with no API key option. The container logs a note saying so.
- Thinking is on by default, so replies include reasoning. Set reasoning_effort to low or off to shorten them; with it off, 1 to 2 of the 10 coding tasks failed on the first answer.
- The task results are 10 tasks with one attempt each, so differences of a task or two between cards are noise.
- Image and video input were not tested; only text chat, tool calls, coding tasks and long-context retrieval were.
- Only the L40S, H100 SXM and RTX PRO 6000 Server Edition were tested. H100 PCIe, H100 NVL, H200, A100 and Blackwell data-center cards were not.
- A cold start takes 12 to 20 minutes (image pull plus 56 GiB FP8 or 106 GiB BF16 weights). One H100 host with a slow download timed out while loading and was replaced.

## Benchmarks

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

![Speed card: 336 tok/s on code (304 overall median) on one H100 SXM; 174 on RTX PRO 6000 and 116 on L40S.](benchmarks/qwen4-speed-card.png)
*Speed card: 336 tok/s on code (304 overall median) on one H100 SXM; 174 on RTX PRO 6000 and 116 on L40S.*

![Time to finish one coding task at each thinking level (median of 10 tasks, whisker = fastest to slowest).](benchmarks/qwen4-time-per-task.png)
*Time to finish one coding task at each thinking level (median of 10 tasks, whisker = fastest to slowest).*

![Tasks whose first answer passed the hidden tests, out of 10, one attempt each.](benchmarks/qwen4-first-answer-passes.png)
*Tasks whose first answer passed the hidden tests, out of 10, one attempt each.*

![Which of the 10 tasks passed, by card and thinking level.](benchmarks/qwen4-task-grid.png)
*Which of the 10 tasks passed, by card and thinking level.*

![GPU energy per finished task (whole-GPU board power, host not included).](benchmarks/qwen4-energy-per-task.png)
*GPU energy per finished task (whole-GPU board power, host not included).*

![Pod cost per finished task at list price, one user at a time.](benchmarks/qwen4-cost-per-task.png)
*Pod cost per finished task at list price, one user at a time.*

![Context window each template ships, and that the weights do not fit a 24 GB card.](benchmarks/qwen4-context-window.png)
*Context window each template ships, and that the weights do not fit a 24 GB card.*

[Back to all models](../../../README.md)
