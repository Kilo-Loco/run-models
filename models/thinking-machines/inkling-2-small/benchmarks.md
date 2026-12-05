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
