# Agent instructions

This repo lists Runpod templates for new open models, with the benchmarks we ran. Steps for adding a model are in [CONTRIBUTING.md](CONTRIBUTING.md). Follow them. The rules below are the ones that are easy to get wrong.

- **Public only.** A Deploy button needs a template that anyone can deploy: `"public": true` plus a 10-character `id`. Never put a private template ID in this repo; leave `id` out and set `"public": false`.
- **Only what was measured.** Every number needs a method and a date. If something wasn't tested, leave the field out or write "not tested". Don't fill gaps from the model card or marketing copy.
- **Don't hand-edit generated files.** The root `README.md` and each `models/<lab>/<model>/README.md` come from `model.json` and `benchmarks.md`. Change those, then run `python3 scripts/build.py`.
- **Article and video stay `null` until published.** Never link a draft or a Google Doc.
- **Keep the repo small and clean.** No API keys, `.env` files or account exports. No videos or files over a few MB: link YouTube and keep stills here. Copy only the images you list in `model.json`.
- **Same lab, same folder.** Reuse the existing `models/<lab>/` folder for a lab that's already listed.

Before you finish:

1. `python3 scripts/build.py` then `python3 scripts/build.py --check` (CI runs the check; the script also rejects bad IDs, dates and folder names).
2. Open one deploy link and confirm it loads the template.
3. Say in your summary what you could not verify.
