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
