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
| **Headline** | 1M context on 80 GB (H100 SXM, FP8): code found at 819,353 tokens. About 300 tok/s on H100 SXM, 175 on RTX PRO 6000 (BF16), 110 on L40S (single requests, not the standard benchmark). |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 48 GB (FP8) | pod | L40S 48GB | $1.09/hr (Secure Cloud list rate, 2026-12-03) | [`668zr2pfaa`](https://console.runpod.io/deploy?template=668zr2pfaa) |
| 80 GB (FP8) | pod | H100 SXM 80GB | $4.39/hr (Secure Cloud list rate, 2026-12-03) | [`ty0aq8mrke`](https://console.runpod.io/deploy?template=ty0aq8mrke) |
| 96 GB (BF16) | pod | RTX PRO 6000 96GB | $2.69/hr (Secure Cloud list rate, 2026-12-03) | [`6n758xgsg2`](https://console.runpod.io/deploy?template=6n758xgsg2) |

## Known limits

- The 48 GB template holds 62,000 tokens of context and 32 concurrent requests. The 80 GB and 96 GB templates hold 1,048,576 and 800,000 tokens.
- Open by default with no API key option. The container logs a note saying so.
- Thinking is on by default, so replies include reasoning. Set reasoning_effort to low or off to shorten them.
- Image and video input were not tested; only text chat, tool calls and long-context retrieval were.
- Only the L40S, H100 SXM and RTX PRO 6000 Server Edition were tested. H100 PCIe, H100 NVL, H200, A100 and Blackwell data-center cards were not.
- First start takes 12 minutes or more (image pull plus 56 GiB FP8 or 106 GiB BF16 weights).

## Benchmarks

### Speed

Quick check, not the standard benchmark: two streamed single requests per card (1,200 generated tokens each) through Runpod's proxy, thinking on, MTP speculative decoding on, tested 2026-12-03. The proxy is in the timing, so these are floors. A standardized run (median over several prompts, client inside the pod) has not been done.

| Card | Weights | Run 1 tok/s | Run 2 tok/s |
|---|---|---|---|
| L40S 48GB | FP8 | 110 | 119 |
| H100 SXM 80GB | FP8 | 299 | 290 |
| RTX PRO 6000 96GB | BF16 | 179 | 167 |

The L40S figures are from the first config; its saved template measured 109 and 114. The H100 saved template measured 319 and 294.

### Context

vLLM `--max-model-len auto` was used to find each card's real limit, and each template ships about 90% of it, except the H100 where the full native window fits.

| Card | Measured max | Shipped | Needle test (inside the pod) |
|---|---|---|---|
| L40S 48GB | 69,632 tokens | 62,000 | code found at 52,883 tokens in 4.5 s |
| H100 SXM 80GB | 1,048,576 (native; KV holds 1,287,129) | 1,048,576 | code found at 819,353 tokens in 25.1 s |
| RTX PRO 6000 96GB | 893,248 tokens | 800,000 | code found at 678,383 tokens in 38.0 s |

Method: a secret code hidden in the middle of repeated filler text, asked for at the end, one request, run from inside the pod so Runpod's 100 s proxy limit does not apply. The L40S template needed `--max-num-seqs 32 --gpu-memory-utilization 0.98`: vLLM's default concurrency crashed at CUDA graph capture on 48 GB.

### Not tested

Output quality against a reference, image and video input, API-key behavior (the templates ship open), cards other than the three above, and the SGLang engine.

[Back to all models](../../../README.md)
