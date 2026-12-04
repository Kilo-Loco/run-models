### Speed and cost by GPU

Six-card run on 2026-12-03, public templates, Secure Cloud list rates. Speed is the median of five requests of 64 texts (random common English words); the long-text column is the median of two requests. Timed inside the pod, so latency from outside includes the network. Texts per dollar = texts/s x 3,600 / hourly price, for a pod that is busy all hour.

| GPU | Price | 512-token texts/s | Texts per dollar | Seconds for one 31,500-token text |
|---|---|---|---|---|
| RTX 2000 Ada 16 GB | $0.24/hr | 37 | 555,000 | 8.5 |
| L4 24 GB | $0.69/hr | 49 | 256,000 | 5.6 |
| A40 48 GB | $0.59/hr | 76 | 464,000 | 3.3 |
| RTX 4090 24 GB | $0.89/hr | 100 | 404,000 | 1.9 |
| L40S 48 GB | $1.09/hr | 103 | 340,000 | 1.7 |
| H100 SXM 80 GB | $4.39/hr | 239 | 196,000 | 1.1 |

The RTX 4090 and H100 pods were throttled by their CPU quota during the run, so those rows may understate those cards. Prices move; re-check before quoting.
