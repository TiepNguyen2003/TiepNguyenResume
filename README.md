# Tiep Nguyen — Pelican Resume & Portfolio Website

A personal resume and portfolio static website built with [Pelican](https://getpelican.com/) and a custom responsive theme (`themes/resume`).

## Quick Start

Install dependencies with [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
```

Build the site into `output/`:

```bash
uv run pelican content
```

Run a local development server with live reload at `http://127.0.0.1:8000`:

```bash
uv run pelican --listen --autoreload
```

Build for production (uses `publishconf.py`):

```bash
uv run pelican content -s publishconf.py
```

## Customizing Content

- **Site metadata (Hero, Education, Contact, Photo, Resume PDF, LinkedIn URL):** Edit the `RESUME` dictionary in `pelicanconf.py`.
- **Experience, About, and Projects:** Edit Markdown files in `content/pages/` (`about.md` and `projects.md`).
- **Blog posts:** Add Markdown files in `content/articles/`.
- **Theme & Styling:** Customize templates in `themes/resume/templates/` and styles in `themes/resume/static/css/style.css`.
