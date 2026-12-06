# B300 Civil War

A live stream where four of the best American open-weight models run head to head on the same Runpod hardware, the day Runpod's new NVIDIA B300 GPUs became available (2026-12-05).

Every contender runs from one public template on 4x B300 (288 GB each, 1,152 GB per pod), so the card is the same and the models are the only variable.

- Stream: not published yet
- Article: not published yet

## The lineup

| | Amazon Ergo | Thinking Machines Inkling 2 Small | NVIDIA Nemotron 3 Ultra | Reflection Beam 1.0 |
|---|---|---|---|---|
| **Size** | 1.1T total / 55B active (MoE) | 594B total / 17B active (MoE) | 550B total / 55B active (hybrid MoE) | 501B total / 23B active (MoE) |
| **Weights** | MXFP4 | NVFP4 | NVFP4 | NVFP4 |
| **Template** | Ergo SGLang - 4xB300 | Inkling 2 Small vLLM - 4x B300 (1152GB) | Nemotron 3 Ultra vLLM - 4x288GB | Beam 1.0 501B vLLM - 4xB300 |
| **Deploy** | [![Deploy](https://img.shields.io/badge/Deploy_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=wh929lmdse) | [![Deploy](https://img.shields.io/badge/Deploy_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=qbif0ovahl) | [![Deploy](https://img.shields.io/badge/Deploy_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=m1sf6mcoj9) | [![Deploy](https://img.shields.io/badge/Deploy_4x_B300-673AB7?style=flat)](https://console.runpod.io/deploy?template=wpty8dzq4d) |
| **Template ID** | `wh929lmdse` | `qbif0ovahl` | `m1sf6mcoj9` | `wpty8dzq4d` |
| **Model page** | [Ergo](../../models/amazon/ergo/README.md) | [Inkling 2 Small](../../models/thinking-machines/inkling-2-small/README.md) | [Nemotron 3 Ultra](../../models/nvidia/nemotron-3-ultra-550b-a55b/README.md) | [Beam](../../models/reflection/beam-1-0-501b-a23b/README.md) |

## Why these four templates

- **Ergo: the 4x B300 template.** Ergo also has an 8x B300 template, but it would give Ergo twice the GPUs of everyone else. The 4x one matches the other three.
- **Inkling 2 Small: the 1M-context template**, not the faceoff one. It serves the model's full 1,048,576-token window, like the other three, and runs speculative decoding (DSpark). The faceoff template (`jj2cjya4vm`) caps context at 131k and turns speculative decoding off.
- **Nemotron 3 Ultra: the vLLM template**, not SGLang. The SGLang template needs `chat_template_kwargs {enable_thinking: true, force_nonempty_content: true}` on every tool call that uses reasoning, which a stock client won't send. vLLM also found the needle faster (39 s vs 50 s). SGLang boots about 3 minutes sooner, if that matters more.
- **Beam 1.0: the only template.**

## These templates are not configured identically

Read from the public templates on 2026-12-05. This is the biggest fairness caveat for the stream.

| | Ergo | Inkling 2 Small (1M) | Nemotron 3 Ultra (vLLM) | Beam 1.0 |
|---|---|---|---|---|
| **Engine** | SGLang (`lmsysorg/sglang:ergo`) | vLLM nightly `f8d3513` | vLLM v0.22.0 | vLLM (pinned image digest) |
| **Context served** | model default (about 1M) | 1,048,576 | 1,048,576 | 1,048,576 (via `MAX_MODEL_LEN`) |
| **Speculative decoding** | none set in the launch command | on (DSpark, 7 tokens) | on (MTP, 5 tokens) | on (DFlash2 drafter, 8 tokens) |
| **Max concurrent sequences** | engine default | 256 | 16 | 8 |
| **Served model name** | `Amazon-FMR/Ergo` (the model path; no name is set) | `thinkingmachines/Inkling-2-Small` | `nvidia/nemotron-3-ultra` | `Beam-1.0-501B-A23B` |
| **API port** | 30000 | 8000 | 8000 | 8000 |
| **Container disk** | 1000 GB | 500 GB | 700 GB | 600 GB |

What this means on stream:

- **Speed is not apples to apples.** Inkling, Nemotron and Beam run speculative decoding and Ergo doesn't, so Ergo's tokens per second measure a different setup. Say so on screen when you show a speed number.
- **Context is level.** All four serve about a 1M-token window, so long-context tests are fair to everyone.
- **Send one request at a time** to each model, as the repo's standard benchmarks do. The concurrency caps differ (256, 16, 8 and engine default) but only matter under load.
- **Leave reasoning at each template's default.** Ergo always reasons, and reasoning tokens count as output on all four.

If a strictly like-for-like speed run matters, the fix is a private copy of the Inkling, Nemotron and Beam templates with the speculative-config flag removed. That is not done and not tested here.

## Ground rules for the demos

The demos are judged on how they look, so the fairness comes from running them the same way.

1. **Same prompt text and same harness for all four models.** The repo's one-shot showcase prompts (run through OpenCode) are one option, and they match the earlier Ergo and Inkling 2 Mini runs.
2. **Settle the retry rule before starting.** One shot each, or best of N for everyone. Never re-roll one model alone.
3. **Default sampling and default reasoning on every model.** The templates don't set temperature or top-p, and what each engine defaults to was not checked. Say so on screen, or set the same values in the client.
4. **Judge on output, not speed.** Ergo is the only template without speculative decoding, so a time-per-task comparison would not be level.
5. **Say up front** that this is the best open model from each lab, at different sizes (17B to 55B active parameters).
6. **Do a throwaway run on all four pods** before going live, and keep backup recordings.

## What is already measured

Nothing here was measured with a common method across all four. These are the numbers the repo already has, from earlier runs on 4x B300.

| Model | Speed | Long-context needle test | Boot, pod created to healthy |
|---|---|---|---|
| Ergo | 125.5 tok/s median (standard method, single request, 2026-12-05) | found at 839,630 tokens in 43.5 s | about 12 min to download (measured); the template's own log note says to expect 20+ min |
| Inkling 2 Small (1M) | 529 and 613 tok/s (two proxy runs, a sanity check, not a benchmark) | found at 898,632 tokens in 25.3 s | about 7.7 min (one boot) |
| Nemotron 3 Ultra (vLLM) | not tested | found at 874,669 tokens in 39 s | about 13 min |
| Beam 1.0 | not tested | found at 855,707 tokens in 27 s | about 11 min |

Sources and methods are on each model page. The needle tests use repetitive filler, so they check retrieval, not long-context reasoning.

Stream results go here once they exist:

| Test | Ergo | Inkling 2 Small | Nemotron 3 Ultra | Beam 1.0 |
|---|---|---|---|---|
| Not run yet | | | | |

## Before going live

1. **Deploy all four well ahead of time.** First boots take 6 to 13+ minutes, and Ergo is the slowest because it downloads about 626 GB. Boot times vary by host.
2. **Pick B300 hosts with CUDA 13.2 for Inkling.** Its template is restricted to CUDA 13.2 hosts. The others need CUDA 13 or newer.
3. **Run one chat request against each pod** and confirm all four answer before the stream starts.
4. **Keep the pod URLs off screen.** All four servers are open with no API key, so anyone with a pod's proxy URL can use it.
5. **Watch for the proxy limit.** The Inkling Small benchmarks note a 100 s limit on Runpod's proxy, so a very long reasoning request may fail through it. Streaming responses is the likely workaround, but that was not tested here.

## Cost

Four 4x B300 pods running at once:

| Template | Price per hour | Rate date |
|---|---|---|
| Ergo | $41.96 | 2026-12-02 |
| Inkling 2 Small | $37.16 | 2026-12-05 |
| Nemotron 3 Ultra | $37.16 | 2026-12-05 |
| Beam 1.0 | $37.16 | 2026-12-05 |
| **Total** | **about $153.44/hr** | mixed dates |

Rates are Secure Cloud list prices as recorded on each model page. Ergo's price is three days older than the rest and is probably out of date, since its 8x rate on 2026-12-05 ($74.32) is exactly twice $37.16. Check the live rate before the stream. Stop all four pods when you finish.
