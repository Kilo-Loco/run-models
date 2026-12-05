<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Inkling 2 Small

*Thinking Machines* · Text, Multimodal

Thinking Machines' 594B MoE (17B active): text and image in, text out, 1M native context. vLLM serves the NVFP4 weights on 4x B300 with the full 1M context.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=qbif0ovahl)

| | |
|---|---|
| **Hugging Face** | [thinkingmachines/Inkling-2-Small](https://huggingface.co/thinkingmachines/Inkling-2-Small) |
| **Size** | 594B total / 17B active (MoE). 1M native context. NVFP4 weights, 363 GiB on disk. |
| **Min GPU** | 4x B300 (1,152 GB) for the full 1M context. 2x B300 (576 GB) loads the weights but holds only about 255k tokens of context. |
| **Last tested** | 2026-12-05 |
| **Headline** | Full 1,048,576-token context on 4x B300: a code hidden in 898,632 tokens of text was found in 25.3 s. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 4x B300 (1M context) | pod | 4x B300 288GB | $37.16/hr (Secure Cloud list rate, 2026-12-05) | [`qbif0ovahl`](https://console.runpod.io/deploy?template=qbif0ovahl) |

## Known limits

- Needs four B300 GPUs on a host with CUDA 13.2. Two B300s fit the weights (184 GiB per GPU) but the context cache holds only about 255k tokens, not 1M.
- Runs a vLLM nightly build pinned to commit f8d3513 (version 0.35.0rc1.dev290), because the release that supports this model was not out on 2026-12-05.
- Open by default with no API key option. The container logs a note saying so.
- A standardized speed benchmark was not run. A single-prompt check through Runpod's proxy gave 529 and 613 tok/s on the 4x B300 pod, which is a sanity check and not a published number.
- Image input was tested once with a two-color image. Output quality against a reference was not tested.
- Only B300 hosts were tested. B200, H200 and GB200 were not.
- The template uses the recipe's 256 concurrent sequences. Concurrent load was not tested.
- A cold start took 7.7 minutes in the one 4x B300 boot measured (image pull, 363 GiB download, load, graph capture).

## Benchmarks

### Context

Tested 2026-12-05 on Secure Cloud B300 hosts (268 GiB per GPU), vLLM nightly f8d3513, DSpark speculative decoding on, NVFP4 weights. Method: a secret code hidden in the middle of repeated filler text, asked for at the end, one request, run from inside the pod so Runpod's 100 s proxy limit does not apply. Cache sizes are the engine's own startup figures.

| Setup | Weights per GPU | Engine context cache | Needle test |
|---|---|---|---|
| 4x B300, 1,048,576 shipped, 256 sequences (public template) | about 92 GiB (tensor parallel 4) | 2,463,245 tokens (2.35 requests at 1M) | code found at 898,632 tokens in 25.3 s |
| 2x B300, 250,000 tested, 32 sequences (no public template) | 184.1 GiB | 254,975 tokens | code found at 199,728 tokens in 4.8 s |

On 2x B300 a 1,048,576-token limit was refused at startup: it needs 74.98 GiB of context cache per GPU and the engine had 61.84 GiB with 32 sequences (57.46 GiB with 256). The 4x B300 weights-per-GPU figure is the checkpoint size divided by four, not a measured value.

### Checks

Run on a fresh 4x B300 pod booted from the saved template with no overrides, 2026-12-05 (the public template `qbif0ovahl` is an exact copy of that template; the copy itself has not been booted): health, `/v1/models`, a chat reply, a tool call (`get_weather`) and an image question (red left, blue right) all passed. The 4x B300 pod was healthy after about 459 s from creation.

### Not tested

A standardized speed benchmark, output quality against a reference, concurrent load, API-key behavior (the template ships open), GPUs other than B300, and the SGLang engine.

[Back to all models](../../../README.md)
