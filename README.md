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
- **Experiences:** Add or edit YAML files in `content/experiences/` (see [Experiences & Tags](#experiences--tags) below).
- **About & Projects:** Edit Markdown files in `content/pages/` (`about.md` and `projects.md`).
- **Blog posts:** Add Markdown files in `content/articles/`.
- **Theme & Styling:** Customize templates in `themes/resume/templates/` and styles in `themes/resume/static/css/style.css`.

## Experiences & Tags

Each experience lives in its own `.yaml` (or `.yml`) file inside `content/experiences/`. Pelican loads all files in that folder on every build and `--autoreload` pass via `plugins/experiences_loader.py` and sorts them by `order` (ascending, falling back to filename).

### YAML Schema

```yaml
order: 1
job_name: Organization or Role Name
job_subtitle: Role Title · Optional Advisor or Subtitle
location: City, State
date: Jan 2026 – Present
bullets:
  - title: Bullet Heading
    description: Detailed impact or contribution description.
skills:
  - Python
  - PyTorch
tag: display homepage
```

### Supported Tags

| Tag | Effect |
| --- | --- |
| `display homepage` | Includes the experience in `HOMEPAGE_EXPERIENCES` and renders it in the **Experience** section on the front page (`index.html`). |

### How Tagging Works

- **Front-page visibility:** Only experiences tagged with `display homepage` appear on the front page. Removing the tag (or omitting `tag`/`tags`) keeps the file loaded in `EXPERIENCES` without displaying it on the homepage.
- **Flexible formats:** Tags are case-insensitive and can be written using either `tag` or `tags` in any of these forms:
  - Single string: `tag: display homepage`
  - Comma-separated string: `tag: display homepage, research`
  - YAML list:
    ```yaml
    tags:
      - display homepage
      - research
    ```
- **Adding new tags:** All normalized tags are exposed on each experience as `exp["tags"]` in `pelicanconf.py`, so you can filter by custom tags (e.g., `research`, `industry`) in `pelicanconf.py` or Jinja2 templates.
