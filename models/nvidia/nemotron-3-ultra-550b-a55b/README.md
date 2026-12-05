<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Nemotron 3 Ultra 550B A55B

*NVIDIA* · Text

NVIDIA's open-weights 550B-parameter hybrid MoE (55B active, NVFP4 build, 328 GiB) with a native 1M-token context, served with vLLM or SGLang on 4x B300.

[![Deploy vLLM, 4x B300](https://img.shields.io/badge/Deploy_vLLM%2C_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=m1sf6mcoj9) [![Deploy SGLang, 4x B300](https://img.shields.io/badge/Deploy_SGLang%2C_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=sul3uuj9pp)

| | |
|---|---|
| **Hugging Face** | [nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4) |
| **Size** | 550B total / 55B active (Mamba-2 + MoE + attention hybrid), NVFP4 routed experts with FP8 Mamba and shared-expert layers, 1M context |
| **Min GPU** | 4x B300 (288 GB each; NVIDIA's card also lists 4x B200, GB200 and GB300, and 8x H100, which we did not test) |
| **Last tested** | 2026-12-05 |
| **Headline** | Needle test passed at 874,669 tokens (83% of the 1M window) on 4x B300, in 39 s on vLLM and 50 s on SGLang. |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| vLLM, 4x B300 | pod | 4x B300 288GB | $37.16/hr (Secure Cloud list rate, 2026-12-05) | [`m1sf6mcoj9`](https://console.runpod.io/deploy?template=m1sf6mcoj9) |
| SGLang, 4x B300 | pod | 4x B300 288GB | $37.16/hr (Secure Cloud list rate, 2026-12-05) | [`sul3uuj9pp`](https://console.runpod.io/deploy?template=sul3uuj9pp) |

## Known limits

- Only 4x B300 was tested. B200, GB200, GB300 and 8x H100 (which NVIDIA's card lists) and the BF16 build were not tested.
- Open by default: no API key. Anyone with the pod's proxy URL can use it.
- First boot downloads about 328 GiB of weights and needs a 700 GB container disk. Healthy about 13 minutes after the pod was created on vLLM and about 10 on SGLang in our tests. Needs a host with CUDA 13.
- Ships the model's full 1,048,576-token window on both engines. The KV cache is not the limit: vLLM reported room for 8.9M tokens and SGLang for 30.6M.
- On SGLang, tool calls together with reasoning need chat_template_kwargs {enable_thinking: true, force_nonempty_content: true} in the request, as NVIDIA's card says.
- Outputs were not checked against a reference. Tests were health, chat, a tool call and a long-input retrieval check, not a quality evaluation.
- Speed was not benchmarked with the standard method.

## Benchmarks

### Speed

Not tested. The standard single-request speed benchmark has not been run on these templates.

### Context

Needle-in-a-haystack run inside each pod on 2026-12-05 (4x B300, template default of 1,048,576 tokens, thinking off): a hidden code in the middle of repeated filler text, asked for with one chat request.

| Engine | Prompt tokens | Share of window | Time | Result |
|---|---|---|---|---|
| vLLM v0.22.0 | 874,669 | 83% | 39 s | code found |
| SGLang v0.5.13 | 874,669 | 83% | 50 s | code found |

The filler is repetitive, so this checks long-input retrieval, not long-context reasoning, and the times are likely shorter than for a real 875k-token document because repeated blocks can hit the prefix cache.

Both servers started at the full 1,048,576-token window, which is the model's native limit. vLLM reported a KV cache of 8,887,888 tokens (8.48x concurrency at full length, with `--max-num-seqs 16`); SGLang reported a KV pool of 30,585,728 tokens. The window is capped by the model, not the cards.

### Smoke test

Run on 2026-12-05 on each engine: health, `/v1/models`, a chat completion, a reasoning field in the response, and a function tool call. All passed on both. Each pod was created from the saved template with no overrides. Those two tested templates were private; the public ones are copies created afterwards in another account, with an identical image, ports, disk, environment and launch command (compared exactly) and a corrected log note. The public copies were not booted separately.

### Boot time

Pod created to healthy on 2026-12-05: about 13 minutes on vLLM and about 10 minutes on SGLang (image pull, 328 GiB download, load, CUDA graph capture). The vLLM pod used 330 GB of its 700 GB container disk and about 261 of 275 GiB of memory on each GPU.

### Engine flags

Both templates use NVIDIA's own recipe from the model card: vLLM with expert parallelism, FP8 KV cache and multi-token-prediction speculative decoding (5 tokens); SGLang with EAGLE speculative decoding. Both run tensor parallel 4.

### Not tested

Output quality against a reference, standard-method speed, API-key behavior (the templates ship open), cards other than 4x B300, and the BF16 build.

[Back to all models](../../../README.md)
