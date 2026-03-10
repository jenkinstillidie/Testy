# Mind-Blown Codex + GitHub Demo

This repo is a tiny "first Codex project" you can run in under 30 seconds.

## What it demonstrates

- Codex can generate production-style code quickly.
- Codex can also generate automated tests.
- GitHub Actions can run those tests automatically on every push/PR.

## Run locally

```bash
python -m unittest discover -s tests -v
```

## Try it quickly

```bash
python -c "from src.mind_blown import render_story; print(render_story('Your Name'))"
```

If you push this to GitHub, the workflow in `.github/workflows/tests.yml` will automatically validate your code every time.
