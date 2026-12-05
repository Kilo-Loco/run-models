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
