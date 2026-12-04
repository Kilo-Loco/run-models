#!/usr/bin/env python3
"""Generate README.md and every models/<lab>/<model>/README.md from model.json files.

    python3 scripts/build.py          # rewrite generated files
    python3 scripts/build.py --check  # exit 1 if generated files are out of date (used by CI)

Standard library only (Python 3.9+).
"""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
DEPLOY_URL = "https://console.runpod.io/deploy?template={id}"
BADGE_COLOR = "673AB7"
GENERATED = "<!-- GENERATED FILE: edit model.json / benchmarks.md and run `python3 scripts/build.py`. -->\n"
REQUIRED = ["name", "lab", "modality", "summary", "huggingface", "templates"]
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TEMPLATE_ID = re.compile(r"^[a-z0-9]{10}$")


def validate(m, path):
    """Fail loudly on the mistakes an agent or a tired human is most likely to make."""
    errs = []
    lab_dir, model_dir = path.parent.parent.name, path.parent.name
    for d in (lab_dir, model_dir):
        if not SLUG.match(d):
            errs.append(f"folder '{d}' must be a lowercase-hyphen slug")
    if not isinstance(m["modality"], list) or not m["modality"]:
        errs.append("modality must be a non-empty list")
    if not m["huggingface"].startswith("https://huggingface.co/"):
        errs.append("huggingface must be an https://huggingface.co/ URL")
    if m.get("last_tested"):
        try:
            date.fromisoformat(m["last_tested"])
        except ValueError:
            errs.append(f"last_tested '{m['last_tested']}' must be YYYY-MM-DD")
    if not m["templates"]:
        errs.append("templates must not be empty (use public: false for a private one)")
    for t in m["templates"]:
        if t.get("type") not in ("pod", "serverless"):
            errs.append(f"template '{t.get('label')}': type must be 'pod' or 'serverless'")
        if t.get("public") and not TEMPLATE_ID.match(t.get("id") or ""):
            errs.append(f"template '{t.get('label')}': public template needs a 10-char lowercase id, got {t.get('id')!r}")
        if not t.get("public") and t.get("id"):
            errs.append(f"template '{t.get('label')}': private template must not have an id in a public repo")
    for key in ("article", "video"):
        v = m.get(key)
        if v is not None and not (isinstance(v, dict) and str(v.get("url", "")).startswith("https://") and v.get("title")):
            errs.append(f"{key} must be null or {{\"title\": ..., \"url\": \"https://...\"}}")
    if errs:
        sys.exit(f"{path.relative_to(ROOT)}:\n  " + "\n  ".join(errs))


def badge(label, url):
    # shields.io static badge: '-' and '_' are escapes, spaces become '_'.
    text = label.replace("-", "--").replace("_", "__").replace(" ", "_")
    img = f"https://img.shields.io/badge/{quote(text, safe='_-')}-{BADGE_COLOR}?style=flat"
    return f"[![{label}]({img})]({url})"


def deploy_badges(m, with_gpu_label=True):
    out = []
    for t in m["templates"]:
        if not t.get("public") or not t.get("id"):
            continue
        label = f"Deploy {t['label']}" if with_gpu_label and len(m["templates"]) > 1 else "Deploy on Runpod"
        out.append(badge(label, DEPLOY_URL.format(id=t["id"])))
    return out


def load():
    models, lab_dirs = [], {}
    for path in sorted(MODELS.glob("*/*/model.json")):
        m = json.loads(path.read_text())
        missing = [k for k in REQUIRED if k not in m]
        if missing:
            sys.exit(f"{path}: missing required keys {missing}")
        validate(m, path)
        if lab_dirs.setdefault(m["lab"], path.parent.parent.name) != path.parent.parent.name:
            sys.exit(f"{path}: lab '{m['lab']}' is already under models/{lab_dirs[m['lab']]}/")
        m["_dir"] = path.parent
        m["_rel"] = path.parent.relative_to(ROOT).as_posix()
        models.append(m)
    models.sort(key=lambda m: (m["lab"].lower(), m["name"].lower()))
    return models


def is_live(m):
    return any(t.get("public") and t.get("id") for t in m["templates"])


def link(obj, fallback="-"):
    return f"[{obj.get('title') or 'Read'}]({obj['url']})" if obj else fallback


def root_readme(models):
    live = [m for m in models if is_live(m)]
    wip = [m for m in models if not is_live(m)]
    L = [GENERATED]
    L.append("# Runpod model templates\n")
    L.append(
        "One-click Runpod templates for new open models, with the benchmarks we ran on them. "
        "Every model is listed under the lab that made it. Press **Deploy** to open the Runpod "
        "deploy flow for that template, or open the model's page for the benchmark visuals, "
        "limits, and links to the article and video.\n"
    )
    L.append("> Pod templates here are public community templates. They are tested on real pods, but they are not Runpod-built images. Each model page lists exactly what was tested and the known limits.\n")
    L.append("## Models by lab\n")
    labs = []
    for m in live:
        if m["lab"] not in labs:
            labs.append(m["lab"])
    for lab in labs:
        L.append(f"### {lab}\n")
        L.append("| Model | Type | Min GPU | Deploy | Details | Article | Video |")
        L.append("|---|---|---|---|---|---|---|")
        for m in [x for x in live if x["lab"] == lab]:
            deploy = "<br>".join(deploy_badges(m))
            page = f"[Benchmarks & notes]({m['_rel']}/README.md)"
            L.append(
                f"| **{m['name']}** | {', '.join(m['modality'])} | {m.get('min_gpu_short') or m.get('min_gpu', '-')} | "
                f"{deploy} | {page} | {link(m.get('article'))} | {link(m.get('video'))} |"
            )
        L.append("")
    if wip:
        L.append("## In progress (templates not public yet)\n")
        L.append("| Lab | Model | Status | Details |")
        L.append("|---|---|---|---|")
        for m in wip:
            L.append(f"| {m['lab']} | **{m['name']}** | Tested privately, not yet deployable | [Notes]({m['_rel']}/README.md) |")
        L.append("")
    L.append("## Adding a model\n")
    L.append("See [CONTRIBUTING.md](CONTRIBUTING.md). Copy `_template/`, fill in `model.json`, run `python3 scripts/build.py`, and open a PR. This README and the model pages are generated, so don't edit them by hand.\n")
    return "\n".join(L)


def model_readme(m):
    L = [GENERATED, f"# {m['name']}\n", f"*{m['lab']}* · {', '.join(m['modality'])}\n", m["summary"] + "\n"]
    badges = deploy_badges(m)
    if badges:
        L.append(" ".join(badges) + "\n")
    else:
        L.append("> No public template yet. It was tested privately and will be listed here once it is public.\n")
    L.append("| | |")
    L.append("|---|---|")
    rows = [("Hugging Face", f"[{m['huggingface'].split('huggingface.co/')[-1]}]({m['huggingface']})"),
            ("Size", m.get("params")), ("Min GPU", m.get("min_gpu")), ("Last tested", m.get("last_tested")),
            ("Headline", m.get("headline_benchmark"))]
    for k, v in rows:
        if v:
            L.append(f"| **{k}** | {v} |")
    L.append("")
    pub = [t for t in m["templates"] if t.get("public") and t.get("id")]
    if pub:
        L.append("## Templates\n")
        L.append("| Template | Type | GPU | Price | Deploy |")
        L.append("|---|---|---|---|---|")
        for t in pub:
            url = DEPLOY_URL.format(id=t["id"])
            L.append(f"| {t['label']} | {t['type']} | {t.get('gpu', '-')} | {t.get('price_per_hr', '-')} | [`{t['id']}`]({url}) |")
        L.append("")
    if m.get("article") or m.get("video"):
        L.append("## Article and video\n")
        if m.get("article"):
            L.append(f"- Article: {link(m['article'])}")
        if m.get("video"):
            L.append(f"- Video: {link(m['video'])}")
        L.append("")
    if m.get("known_limits"):
        L.append("## Known limits\n")
        L += [f"- {x}" for x in m["known_limits"]]
        L.append("")
    bench = m["_dir"] / "benchmarks.md"
    if bench.exists() or m.get("images"):
        L.append("## Benchmarks\n")
        if bench.exists():
            L.append(bench.read_text().strip() + "\n")
        for img in m.get("images", []):
            if not (m["_dir"] / img["file"]).exists():
                sys.exit(f"{m['_rel']}: image not found: {img['file']}")
            L.append(f"![{img['caption']}]({img['file']})\n*{img['caption']}*\n")
    L.append("[Back to all models](../../../README.md)\n")
    return "\n".join(L)


def main():
    check = "--check" in sys.argv
    models = load()
    outputs = {ROOT / "README.md": root_readme(models)}
    for m in models:
        outputs[m["_dir"] / "README.md"] = model_readme(m)
    stale = []
    for path, text in outputs.items():
        if check:
            if not path.exists() or path.read_text() != text:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.write_text(text)
    if check and stale:
        sys.exit("Out of date (run `python3 scripts/build.py`):\n  " + "\n  ".join(stale))
    print(("Checked" if check else "Wrote") + f" {len(outputs)} files for {len(models)} models.")


if __name__ == "__main__":
    main()
