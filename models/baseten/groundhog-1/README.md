<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# groundhog-1

*Baseten* · Decision

Baseten (baselabs) decision model: typed questions in, probabilities out. 26B mixture of experts.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=74fqraafte)

| | |
|---|---|
| **Hugging Face** | [baselabs/groundhog-1](https://huggingface.co/baselabs/groundhog-1) |
| **Size** | 26B MoE (about 4B active) |
| **Min GPU** | 80 GB (A100 80GB). The model is 49.4 GiB. |
| **Last tested** | 2026-11-21 |
| **Headline** | A 16k-token state in 4.1 s on A100 80GB (bison-1 took 16 s). 44,000 state tokens shipped. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| A100 80GB | pod | A100 80GB | - | [`74fqraafte`](https://console.runpod.io/deploy?template=74fqraafte) |

## Known limits

- Max state about 48k tokens on an 80 GB card (out of memory near 50k); 44,000 shipped.
- Text only.
- Does not work split across two 48 GB cards (outputs were NaN).
- Open by default; set API_KEY to require a key.

[Back to all models](../../../README.md)
