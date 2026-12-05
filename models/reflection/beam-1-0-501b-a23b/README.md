<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# Reflection Beam 1.0 501B A23B

*Reflection* · Text

Reflection's open-weights 501B-parameter MoE (23B active, NVFP4 build, 273 GiB) with a native 1M-token context, served with vLLM on 4x B300.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=wpty8dzq4d)

| | |
|---|---|
| **Hugging Face** | [reflection/Beam-1.0-501B-A23B-NVFP4](https://huggingface.co/reflection/Beam-1.0-501B-A23B-NVFP4) |
| **Size** | 501B total / 23B active (MoE), NVFP4, 1M context |
| **Min GPU** | 4x B300 (288 GB each; Reflection's docs list four B300 SXM on NVLink) |
| **Last tested** | 2026-12-05 |
| **Headline** | Needle test passed at 855,707 tokens (82% of the 1M window) in 27 s on 4x B300 (vLLM). |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| 4x B300 | pod | 4x B300 288GB | $37.16/hr (Secure Cloud list rate, 2026-12-05) | [`wpty8dzq4d`](https://console.runpod.io/deploy?template=wpty8dzq4d) |

## Known limits

- Only 4x B300 was tested. Other cards (B200, H100, H200) and the BF16 and FP8 builds were not tested.
- Open by default: no API key. Anyone with the pod's proxy URL can use it.
- First boot downloads about 277 GiB (weights plus the 3.6 GiB DFlash2 drafter) and needs a 600 GB container disk. Healthy about 11 minutes after the pod was created in our test.
- Ships the full 1,048,576-token window with 8 concurrent requests. Reflection's own vLLM guide uses 262,144; set the MAX_MODEL_LEN environment variable to lower it.
- Outputs were not checked against a reference. Tests were health, chat, a tool call and a long-input retrieval check, not a quality evaluation.
- Speed was not benchmarked with the standard method.

## Benchmarks

### Speed

Not tested. The standard single-request speed benchmark has not been run on this template.

### Context

Needle-in-a-haystack run inside the pod on 2026-12-05 (vLLM, 4x B300, template default of 1,048,576 tokens): a hidden code in the middle of repeated filler text, asked for with one chat request. 855,707 prompt tokens (82% of the window) came back correct in 27 s. The filler is repetitive, so this checks long-input retrieval, not long-context reasoning.

The server also started at the full 1,048,576-token window. vLLM reported a KV cache of 16,001,190 tokens (about 15.3x concurrency at full length), so the window is capped by the model, not the cards.

### Smoke test

Run on 2026-12-05, once from a hand-launched pod and again after restarting the same pod from the saved template. Both passed: health, `/v1/models`, a chat completion, a reasoning field in the response, and a function tool call.

### Boot time

Pod created to healthy: about 11 minutes (image pull, 277 GiB download, load, kernel warm-up). Restart from the saved template: healthy about 7 minutes after the restart, including a 2.5 minute re-download.

[Back to all models](../../../README.md)
