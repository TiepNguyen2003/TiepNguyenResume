from pathlib import Path
import yaml
from pelican import signals

HOMEPAGE_TAG = "display homepage"


def _normalize_tags(raw_tags):
    if not raw_tags:
        return []
    if isinstance(raw_tags, str):
        return [t.strip().lower() for t in raw_tags.split(",") if t.strip()]
    return [str(t).strip().lower() for t in raw_tags if str(t).strip()]


def load_experiences(content_path):
    exp_dir = Path(content_path) / "experiences"
    if not exp_dir.exists():
        return []

    items = []
    for path in sorted(list(exp_dir.glob("*.yaml")) + list(exp_dir.glob("*.yml"))):
        with path.open("r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        tags = _normalize_tags(data.get("tags")) + _normalize_tags(data.get("tag"))
        items.append(
            {
                "slug": path.stem,
                "order": data.get("order", 9999),
                "job_name": data.get("job_name", ""),
                "job_subtitle": data.get("job_subtitle", ""),
                "location": data.get("location", ""),
                "date": data.get("date", ""),
                "bullets": data.get("bullets") or [],
                "skills": data.get("skills") or [],
                "tags": tags,
            }
        )

    items.sort(key=lambda item: (item["order"], item["slug"]))
    return items


def inject_experiences(generators):
    if not generators:
        return
    experiences = load_experiences(generators[0].path)
    homepage_experiences = [
        exp for exp in experiences if HOMEPAGE_TAG in exp["tags"]
    ]
    for gen in generators:
        gen.context["EXPERIENCES"] = experiences
        gen.context["HOMEPAGE_EXPERIENCES"] = homepage_experiences


def register():
    signals.all_generators_finalized.connect(inject_experiences)
