<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# bison-1

*Baseten* · Decision

Baseten (baselabs) decision model: typed questions in, probabilities out. 31B dense.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=vonno39apq)

| | |
|---|---|
| **Hugging Face** | [baselabs/bison-1](https://huggingface.co/baselabs/bison-1) |
| **Size** | 31B dense |
| **Min GPU** | 80 GB (A100 80GB) |
| **Last tested** | 2026-11-21 |
| **Headline** | About 0.25 s for three questions on a short state, 2.0 s at 4k tokens (A100 80GB). 32,768 state tokens shipped. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| A100 80GB | pod | A100 80GB | - | [`vonno39apq`](https://console.runpod.io/deploy?template=vonno39apq) |

## Known limits

- Max state about 32k tokens on 80 GB (native 131k) because memory grows with the square of the length.
- Text only.
- Open by default; set API_KEY to require a key.

[Back to all models](../../../README.md)
