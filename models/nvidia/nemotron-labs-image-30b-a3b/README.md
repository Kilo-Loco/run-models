<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Nemotron-Labs-Image-30B-A3B

*NVIDIA* · Image

NVIDIA's autoregressive text-to-image model (30B MoE, 3B active) with a bundled decoder. Templates tested privately; not yet public.

> No public template yet. It was tested privately and will be listed here once it is public.

| | |
|---|---|
| **Hugging Face** | [nvidia/Nemotron-Labs-Image-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B) |
| **Size** | 30B total / 3B active (MoE). Autoregressive image generator with a bundled decoder. |
| **Min GPU** | 80 GB (A100 80GB, H100 80GB, RTX PRO 6000 96GB). CUDA 13 host. |
| **Last tested** | 2026-11-25 |
| **Headline** | A100 80GB: 26 s per 1024x1024 image warm; 8 at once finish in 52 s (about 9 images/min, about $4 per 1,000 images). Serverless cold start 88 s with the Hugging Face model cache. |

## Known limits

- Only 1024x1024 and 1184x880 work.
- Needs an 80 GB+ GPU and a CUDA 13 host.
- Pod first boot downloads 124 GiB (about 18-25 minutes).
- A seed repeats only under identical conditions.
- Unrequested background text is often garbled.

[Back to all models](../../../README.md)
