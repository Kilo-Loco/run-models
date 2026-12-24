<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->

# GLM-5.4

*Z.ai* · Text

Z.ai's 754B-parameter open-weights MoE reasoning model with a 1M-token context, served with vLLM on 8x B200.

[![Deploy on Runpod](https://img.shields.io/badge/Deploy_on_Runpod-673AB7?style=flat)](https://console.runpod.io/deploy?template=k0uwtgimvj)

| | |
|---|---|
| **Hugging Face** | [zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) |
| **Size** | 754B total / about 32B active (MoE), MXFP8 weights (727 GiB), 1M context |
| **Min GPU** | 8x B200 (180 GB each), the only setup we tested |
| **Last tested** | 2026-12-23 |
| **Headline** | 8x B200: 89.3 tok/s for one user, 3,259 tok/s in total for 128 users at once ($6.13 per 1M output tokens if the pod stays busy). |

## Templates

| Template | Type | GPU | Price | Deploy |
|---|---|---|---|---|
| vLLM, 8x B200 | pod | 8x B200 180GB | $71.92/hr (Secure Cloud list rate, 2026-12-23) | [`k0uwtgimvj`](https://console.runpod.io/deploy?template=k0uwtgimvj) |

## Known limits

- Image and video input is unreliable on this setup, so only text is listed. When both sides of an image are multiples of 28 pixels (224x224, 448x448, 896x896), the server returned wrong answers with no error: 11 of 96 correct, against 72 of 72 at other sizes. The cause is not known.
- Only 8x B200 was tested. No other card or GPU count was tried.
- First boot takes about 26 minutes: it downloads 727 GiB of weights and compiles kernels. The template uses a 1,500 GB container disk and needs a CUDA 13 host.
- Open by default: no API key. Anyone with the pod's proxy URL can use it.
- Thinking is always on and defaults to max, so a visible answer took a median of 8.5 s. Setting reasoning_effort to low cut that to 0.07 s; answer quality was not compared.
- Expensive for one person: $228 per 1M output tokens with a single user, because the whole pod serves one request.
- A new question about an already loaded document sometimes missed the cache (5 of 15) and took the full first-read time.
- Custom GLM-5.4 License: read it before commercial use. It asks some large Model-as-a-Service operators to pass a Z.ai security review.
- No recognized quality benchmark (GPQA, AIME, SWE-bench, Terminal-Bench) was run.

## Benchmarks

All tests ran on 2026-12-23 on 8x B200 pods (Secure Cloud, $71.92/hr that day) with vLLM, MXFP8 weights and an NVFP4 KV cache. The test client ran inside the pod, so Runpod's proxy is not in the timings.

### Speed, one user

Streamed chat requests, one at a time: 5 prompts (2 code, 3 prose) x 3 runs, up to 1,500 output tokens, one warm-up excluded. Speed is output tokens per second after the first token, and thinking tokens count as output.

| Card | Median tok/s | Time to first token |
|---|---|---|
| 8x B200 | 89.3 | 0.07 s |

The first token is a thinking token, not the visible answer. A second pod gave the same median.

### Many users at once

About 950 tokens in and 512 out per request, unique prompts (no cache hits), 3 requests per user, 3 rounds per level, medians. No request failed.

| Users | Total tok/s | Per user tok/s | First token, median / p95 | Cost per 1M output tokens |
|---|---|---|---|---|
| 1 | 88 | 88.9 | 0.08 / 0.10 s | $227.80 |
| 4 | 310 | 80.2 | 0.24 / 0.25 s | $64.53 |
| 8 | 509 | 67.1 | 0.41 / 0.47 s | $39.23 |
| 16 | 810 | 54.8 | 0.78 / 0.81 s | $24.65 |
| 32 | 1,441 | 49.0 | 0.95 / 1.47 s | $13.87 |
| 64 | 2,088 | 36.3 | 1.56 / 2.73 s | $9.57 |
| 128 | 3,259 | 28.7 | 2.18 / 5.07 s | $6.13 |

Cost is the pod price divided by output tokens, assuming the pod is constantly busy at that level. Total speed was still rising at 128 users; more were not tested.

### Long documents

Time to first token, one user, 5 documents per size, medians.

| Document | First read | Follow-up, cache hit | Follow-ups that hit the cache |
|---|---|---|---|
| 13k tokens | 0.60 s | 0.08 s | 3 of 5 |
| 53k tokens | 2.52 s | 0.08 s | 3 of 5 |
| 167k tokens | 8.94 s | 0.12 s | 4 of 5 |

In a separate 13k test, continuing the same chat hit the cache 8 of 8 times.

Needle test: a code hidden in filler text was found in a 942,672-token prompt (90% of the 1,048,576-token window) in 108.8 s. This checks retrieval, not reasoning over a long text.

### Wait for the visible answer

10 everyday questions x 2, one user.

| Thinking | Median | Range |
|---|---|---|
| Max (default) | 8.5 s | 1.6 to 20.0 s |
| Low | 0.07 s | 0.07 to 0.12 s |

### Short coding tasks

10 small coding tasks with hidden tests, one attempt each, one at a time. The tasks are easy, so this shows time and cost, not how good the model is at coding.

| Thinking | Passed | Median time | Median pod cost |
|---|---|---|---|
| Max (default) | 10/10 | 9.4 s | $0.19 |
| Low | 10/10 | 2.0 s | $0.04 |

### Images and video

Solid-color images, asked for the color.

| Image size | Correct |
|---|---|
| Both sides multiples of 28 px (16 sizes) | 11 of 96 |
| Other sizes (12 sizes) | 72 of 72 |

Two-color video clips behaved the same way: 0 of 10 at 224x224, 20 of 20 at other sizes. Naming the direction of motion at 640x480 was right 7 of 10 times. Resizing so that one side is not a multiple of 28 may avoid the problem (224x240 was right 6 of 6 times), but it was not tested as a fix.

### Smoke test and boot

A pod created from the saved template, with one extra port opened to download results, was ready about 26 minutes after creation. Text, a tool call and a 400x200 image passed. A 224x224 video failed, as described above.

The tested template was private. The public one is a copy in another account with the same image, launch command, disk, port and environment; only its startup log note was corrected. The public copy has not been booted separately.

### Not tested

Quality on a recognized benchmark, comparison with other models, more than 128 users, cards other than 8x B200, and other engines.

![Total output speed of one 8x B200 pod with 1 to 128 users at once. Higher is better.](benchmarks/glm-5-4-users-speed.png)
*Total output speed of one 8x B200 pod with 1 to 128 users at once. Higher is better.*

![Pod cost per 1M output tokens, assuming the pod is constantly busy at that level. Lower is better.](benchmarks/glm-5-4-cost-per-million.png)
*Pod cost per 1M output tokens, assuming the pod is constantly busy at that level. Lower is better.*

![Time to first token on long documents: first read against a follow-up that hits the cache. Lower is better.](benchmarks/glm-5-4-long-documents.png)
*Time to first token on long documents: first read against a follow-up that hits the cache. Lower is better.*

![Wait for the first word of the visible answer at max and low thinking. Lower is better.](benchmarks/glm-5-4-wait-for-answer.png)
*Wait for the first word of the visible answer at max and low thinking. Lower is better.*

[Back to all models](../../../README.md)
