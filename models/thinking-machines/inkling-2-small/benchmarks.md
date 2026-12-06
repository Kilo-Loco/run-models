### Context

Tested 2026-12-05 on Secure Cloud B300 hosts (268 GiB per GPU), vLLM nightly f8d3513, DSpark speculative decoding on, NVFP4 weights. Method: a secret code hidden in the middle of repeated filler text, asked for at the end, one request, run from inside the pod so Runpod's 100 s proxy limit does not apply. Cache sizes are the engine's own startup figures.

| Setup | Weights per GPU | Engine context cache | Needle test |
|---|---|---|---|
| 4x B300, 1,048,576 shipped, 256 sequences (public template) | 91.55 GiB (tensor parallel 4, measured on the faceoff pod) | 2,463,245 tokens (2.35 requests at 1M) | code found at 898,632 tokens in 25.3 s |
| 2x B300, 250,000 tested, 32 sequences (no public template) | 184.1 GiB | 254,975 tokens | code found at 199,728 tokens in 4.8 s |

On 2x B300 a 1,048,576-token limit was refused at startup: it needs 74.98 GiB of context cache per GPU and the engine had 61.84 GiB with 32 sequences (57.46 GiB with 256).

### Checks

Run on a fresh 4x B300 pod booted from the saved template with no overrides, 2026-12-05 (the public template `qbif0ovahl` is an exact copy of that template; the copy itself has not been booted): health, `/v1/models`, a chat reply, a tool call (`get_weather`) and an image question (red left, blue right) all passed. The 4x B300 pod was healthy after about 459 s from creation.

### Faceoff template

Tested 2026-12-06 on a fresh 4x B300 pod booted from the template with no overrides and no network volume (the public template `jj2cjya4vm` is an exact copy of the tested one; the copy itself has not been booted). Same vLLM build and NVFP4 weights, with tensor parallel 4, `--max-model-len 131072`, `--max-num-seqs 8` and no speculative decoding, so it can be compared like for like with other models run the same way.

| Check | Result |
|---|---|
| Engine log | `speculative_config=None`, `max_seq_len=131072` |
| Weights per GPU | 91.55 GiB |
| Engine context cache | 421,197 tokens (3.2 requests at 131,072) |
| Needle test (inside the pod) | code found at 99,870 tokens in 2.0 s |
| Smoke test | health, `/v1/models`, chat, reasoning field, tool call all passed; healthy after about 388 s |
| Container disk used | 364 GB of 500 GB |
| Quick speed check | 252 and 271 tok/s |

The quick speed check is one code prompt of 1,200 output tokens, two runs through Runpod's proxy. It is a sanity check, not a benchmark. The 1M template gave 529 and 613 tok/s the same way, but it runs speculative decoding and more concurrent sequences, so the two numbers do not measure the same setup.

### Not tested

A standardized speed benchmark, output quality against a reference, concurrent load, API-key behavior (the template ships open), GPUs other than B300, and the SGLang engine.
