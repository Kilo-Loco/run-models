# Adding a model

Each model lives at `models/<lab>/<model>/`. The root README and every model page are generated from `model.json` and `benchmarks.md`, so the list stays alphabetical by lab with no manual table editing.

1. `cp -r _template models/<lab-slug>/<model-slug>` (lowercase, hyphens: `models/amazon/ergo`).
2. Edit `model.json`. Only templates with `"public": true` and an `id` get a Deploy button. Leave `id` out for a template that is still private; the model shows under "In progress".
3. Put the speed and cost tables you actually measured in `benchmarks.md`, and the visuals in `benchmarks/`. List each image under `images` with a caption.
4. When the article or video is published, set `"article": {"title": "...", "url": "..."}` and/or `"video": {...}`. Rebuild. Nothing else changes.
5. `python3 scripts/build.py`, commit the generated READMEs, open a PR. CI fails if they are out of date.

## Rules

- Link only what is public: template IDs that anyone can deploy and published articles and videos.
- Every number needs a method line and a date next to it. Prices move; say which day.
- Keep large video files out of git (GitHub rejects files over 100 MB). Link to YouTube instead and keep stills here.
- Never commit API keys, `.env` files, or account exports.

Agents: see [AGENTS.md](AGENTS.md).
