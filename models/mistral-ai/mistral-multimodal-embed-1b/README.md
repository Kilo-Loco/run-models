<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Mistral Multimodal Embed 1B

*Mistral AI* · Embedding, Multimodal

Mistral's 1.24B multimodal embedding model: text, image and video in, 1,024-d vectors out. Runs on a 16 GB card.

[![Deploy 16 GB](https://img.shields.io/badge/Deploy_16_GB-673AB7?style=flat)](https://console.runpod.io/deploy?template=g0zd8owiz3) [![Deploy 24 GB](https://img.shields.io/badge/Deploy_24_GB-673AB7?style=flat)](https://console.runpod.io/deploy?template=vgzykaym4v)

| | |
|---|---|
| **Hugging Face** | [mistralai/Mistral-Multimodal-Embed-1B](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) |
| **Size** | 1.24B, 1,024-d embeddings. Apache-2.0. |
| **Min GPU** | 16 GB (RTX 2000 Ada); 24 GB card for longer text (RTX 4090, L4) |
| **Last tested** | 2026-12-03 |
| **Headline** | 239 texts/s on H100; cheapest per text on RTX 2000 Ada (about 555,000 512-token texts per dollar). |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 16 GB | pod | 16 GB card | - | [`g0zd8owiz3`](https://console.runpod.io/deploy?template=g0zd8owiz3) |
| 24 GB | pod | 24 GB card | - | [`vgzykaym4v`](https://console.runpod.io/deploy?template=vgzykaym4v) |

## Known limits

- Custom FastAPI server shipped inside the template (no vLLM recipe exists).
- Open by default; set API_KEY to protect every route except /health.
- Max text tokens: 32,768 on the 16 GB template, 45,000 on the 24 GB template.
- Image and video speeds depend on the host CPU, so they are not ranked by GPU.

## Benchmarks

### Speed and cost by GPU

Six-card run on 2026-12-03, public templates, Secure Cloud list rates. Speed is the median of five requests of 64 texts (random common English words); the long-text column is the median of two requests. Timed inside the pod, so latency from outside includes the network. Texts per dollar = texts/s x 3,600 / hourly price, for a pod that is busy all hour.

| GPU | Price | 512-token texts/s | Texts per dollar | Seconds for one 31,500-token text |
|---|---|---|---|---|
| RTX 2000 Ada 16 GB | $0.24/hr | 37 | 555,000 | 8.5 |
| L4 24 GB | $0.69/hr | 49 | 256,000 | 5.6 |
| A40 48 GB | $0.59/hr | 76 | 464,000 | 3.3 |
| RTX 4090 24 GB | $0.89/hr | 100 | 404,000 | 1.9 |
| L40S 48 GB | $1.09/hr | 103 | 340,000 | 1.7 |
| H100 SXM 80 GB | $4.39/hr | 239 | 196,000 | 1.1 |

The RTX 4090 and H100 pods were throttled by their CPU quota during the run, so those rows may understate those cards. Prices move; re-check before quoting.

![Text and photos land on the same map: 2D projection of 5,000 COCO photos with real vectors from the template.](benchmarks/embedding-map-poster.png)
*Text and photos land on the same map: 2D projection of 5,000 COCO photos with real vectors from the template.*

![Embedding space, 3D still.](benchmarks/embedding-3d-still-space.png)
*Embedding space, 3D still.*

![A vector from the template.](benchmarks/embedding-vector-still.png)
*A vector from the template.*

[Back to all models](../../../README.md)
