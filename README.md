<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Runpod model templates

One-click Runpod templates for new open models, with the benchmarks we ran on them. Every model is listed under the lab that made it. Press **Deploy** to open the Runpod deploy flow for that template, or open the model's page for the benchmark visuals, limits, and links to the article and video.

> Pod templates here are public community templates. They are tested on real pods, but they are not Runpod-built images. Each model page lists exactly what was tested and the known limits.

## Models by lab

### Amazon

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Amazon Ergo** | Text | 4x B300 | [![Deploy 4x B300](https://img.shields.io/badge/Deploy_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=wh929lmdse)<br>[![Deploy 8x B300](https://img.shields.io/badge/Deploy_8x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=0mbmymnoc8) | [Benchmarks & notes](models/amazon/ergo/README.md) | [How to Run Amazon Ergo on Runpod: Setup and Benchmarks](https://www.runpod.io/blog/how-to-run-amazon-ergo-on-runpod) | - |

### Baseten

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **bison-1** | Decision | 80 GB (A100) | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=vonno39apq) | [Benchmarks & notes](models/baseten/bison-1/README.md) | - | - |
| **groundhog-1** | Decision | 80 GB (A100) | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=74fqraafte) | [Benchmarks & notes](models/baseten/groundhog-1/README.md) | - | - |

### Mistral AI

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Mistral Multimodal Embed 1B** | Embedding, Multimodal | 16 GB | [![Deploy 16 GB](https://img.shields.io/badge/Deploy_16_GB-673AB7?style=flat)](https://console.runpod.io/deploy?template=g0zd8owiz3)<br>[![Deploy 24 GB](https://img.shields.io/badge/Deploy_24_GB-673AB7?style=flat)](https://console.runpod.io/deploy?template=vgzykaym4v) | [Benchmarks & notes](models/mistral-ai/mistral-multimodal-embed-1b/README.md) | - | - |

### NVIDIA

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Nemotron 3 Ultra 550B A55B** | Text | 4x B300 | [![Deploy vLLM, 4x B300](https://img.shields.io/badge/Deploy_vLLM%2C_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=m1sf6mcoj9)<br>[![Deploy SGLang, 4x B300](https://img.shields.io/badge/Deploy_SGLang%2C_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=sul3uuj9pp) | [Benchmarks & notes](models/nvidia/nemotron-3-ultra-550b-a55b/README.md) | - | - |

### Qwen

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Qwen4 35B A3B** | Text, Multimodal | 48 GB (FP8) | [![Deploy 48 GB (FP8)](https://img.shields.io/badge/Deploy_48_GB_%28FP8%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=668zr2pfaa)<br>[![Deploy 80 GB (FP8)](https://img.shields.io/badge/Deploy_80_GB_%28FP8%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=ty0aq8mrke)<br>[![Deploy 96 GB (BF16)](https://img.shields.io/badge/Deploy_96_GB_%28BF16%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=6n758xgsg2) | [Benchmarks & notes](models/qwen/qwen4-35b-a3b/README.md) | - | - |

### Reflection

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Reflection Beam 1.0 501B A23B** | Text | 4x B300 | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=wpty8dzq4d) | [Benchmarks & notes](models/reflection/beam-1-0-501b-a23b/README.md) | - | - |

### Tencent

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Hy4 Flash (FP8)** | Multimodal | 4x 80 GB | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=aekne3q9yx) | [Benchmarks & notes](models/tencent/hy4-flash-fp8/README.md) | - | - |

### Thinking Machines

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **Inkling 2 Mini** | Text, Multimodal | 24 GB (4-bit GGUF) | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=8a3nnnad2v) | [Benchmarks & notes](models/thinking-machines/inkling-2-mini/README.md) | [Inkling 2 Mini on Runpod](https://www.runpod.io/blog/inkling-2-mini-on-runpod) | - |
| **Inkling 2 Small** | Text, Multimodal | 4x B300 (1,152 GB) | [![Deploy 4x B300 (1M context)](https://img.shields.io/badge/Deploy_4x_B300_%281M_context%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=qbif0ovahl)<br>[![Deploy 4x B300 (faceoff: 131k context, no speculative decoding)](https://img.shields.io/badge/Deploy_4x_B300_%28faceoff%3A_131k_context%2C_no_speculative_decoding%29-673AB7?style=flat)](https://console.runpod.io/deploy?template=jj2cjya4vm) | [Benchmarks & notes](models/thinking-machines/inkling-2-small/README.md) | - | - |

### Z.ai

| Model | Type | Min GPU | Deploy | Details | Article | Video |
|---|---|---|---|---|---|---|
| **GLM-5.4** | Text | 8x B200 | [![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=k0uwtgimvj) | [Benchmarks & notes](models/z-ai/glm-5-4/README.md) | - | - |

## In progress (templates not public yet)

| Lab | Model | Status | Details |
|---|---|---|---|
| NVIDIA | **Nemotron-Labs-Image-30B-A3B** | Tested privately, not yet deployable | [Notes](models/nvidia/nemotron-labs-image-30b-a3b/README.md) |

## Adding a model

See [CONTRIBUTING.md](CONTRIBUTING.md). Copy `_template/`, fill in `model.json`, run `python3 scripts/build.py`, and open a PR. This README and the model pages are generated, so don't edit them by hand.
