<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Hy4 Flash (FP8)

*Tencent* · Multimodal

Tencent Hunyuan's 220B open model with 1M context; image and text in, text out. FP8 weights on 4 or more 80 GB GPUs.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=aekne3q9yx)

| | |
|---|---|
| **Hugging Face** | [tencent/Hy4-flash-FP8](https://huggingface.co/tencent/Hy4-flash-FP8) |
| **Size** | 220B, 1M context. Image and text in, text out. |
| **Min GPU** | 4x 80 GB (4x H100, 4x H200 or 8x H200) |
| **Last tested** | 2026-11-23 |
| **Headline** | 77.5 tok/s on 8x H200, 76.3 on 4x H200, 71.4 on 4x H100 (median, one request at a time, vLLM with speculative decoding, FP8). |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 4x+ 80 GB | pod | 4x H100 / 4x H200 / 8x H200 | - | [`aekne3q9yx`](https://console.runpod.io/deploy?template=aekne3q9yx) |

## Known limits

- Needs 4 or more 80 GB GPUs.
- One image per prompt, no video.
- Open by default.
- 650 GB container disk.

[Back to all models](../../../README.md)
