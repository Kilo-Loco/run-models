<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Inkling 2 Mini

*Thinking Machines* · Text, Multimodal

Thinking Machines' 26.4B MoE (3.4B active, looped layers): text and image in, text out, 1M native context.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=8a3nnnad2v)

| | |
|---|---|
| **Hugging Face** | [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| **Size** | 26.4B total / 3.4B active (MoE, looped layers). 1M native context. |
| **Min GPU** | 24 GB with the 4-bit GGUF (RTX 4090). 32 GB for native weights (RTX PRO 4500, RTX 5090). 96 GB for the 1M context. |
| **Last tested** | 2026-11-21 |
| **Headline** | 180 tok/s on RTX PRO 6000 (SGLang + DSpark, median). 69.5 tok/s on RTX 4090 (4-bit GGUF, median). 1M context on 96 GB. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| Pod | pod | - | - | [`8a3nnnad2v`](https://console.runpod.io/deploy?template=8a3nnnad2v) |

## Article and video

- Article: [Inkling 2 Mini on Runpod](https://www.runpod.io/blog/inkling-2-mini-on-runpod)

## Known limits

- Native weights need a Hopper or Blackwell GPU (H100 and A100 both failed). The 4-bit GGUF is the option for Ada and older cards.
- vLLM templates are open with no API key; the SGLang and llama.cpp templates take an optional key.

[Back to all models](../../../README.md)
