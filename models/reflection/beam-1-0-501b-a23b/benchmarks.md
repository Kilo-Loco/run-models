### Speed

Not tested. The standard single-request speed benchmark has not been run on this template.

### Context

Needle-in-a-haystack run inside the pod on 2026-12-05 (vLLM, 4x B300, template default of 1,048,576 tokens): a hidden code in the middle of repeated filler text, asked for with one chat request. 855,707 prompt tokens (82% of the window) came back correct in 27 s. The filler is repetitive, so this checks long-input retrieval, not long-context reasoning.

The server also started at the full 1,048,576-token window. vLLM reported a KV cache of 16,001,190 tokens (about 15.3x concurrency at full length), so the window is capped by the model, not the cards.

### Smoke test

Run on 2026-12-05, once from a hand-launched pod and again after restarting the same pod from the saved template. Both passed: health, `/v1/models`, a chat completion, a reasoning field in the response, and a function tool call.

### Boot time

Pod created to healthy: about 11 minutes (image pull, 277 GiB download, load, kernel warm-up). Restart from the saved template: healthy about 7 minutes after the restart, including a 2.5 minute re-download.
