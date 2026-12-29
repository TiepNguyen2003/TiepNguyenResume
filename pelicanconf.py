from pathlib import Path
import yaml

AUTHOR = "Tiep Nguyen"
SITENAME = "Tiep Nguyen"
SITESUBTITLE = "Aspiring Software Engineer · Machine Learning & Computer Vision"
SITEURL = ""

PATH = "content"
ARTICLE_PATHS = ["articles"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["extra", "images", "files"]

TIMEZONE = "America/Los_Angeles"
DEFAULT_LANG = "en"

# Custom resume theme
THEME = "themes/resume"

# Disable feeds during local development
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Clean URL structure
ARTICLE_URL = "blog/{slug}/"
ARTICLE_SAVE_AS = "blog/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
ARCHIVES_SAVE_AS = "blog/index.html"
CATEGORY_URL = "category/{slug}/"
CATEGORY_SAVE_AS = "category/{slug}/index.html"
TAG_URL = "tag/{slug}/"
TAG_SAVE_AS = "tag/{slug}/index.html"
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""

DEFAULT_PAGINATION = 10
RELATIVE_URLS = True

# Markdown extensions
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
        "markdown.extensions.toc": {},
    },
    "output_format": "html5",
}

# Navigation links shown in the top bar
NAV_LINKS = [
    ("Experience", "#experience"),
    ("Education", "#education"),
    ("About", "about/"),
    ("Projects", "projects/"),
    ("Blog", "blog/"),
]

# Structured resume data powering the homepage
RESUME = {
    "name": "Tiep Nguyen",
    "headline": "Aspiring Software Engineer",
    "focus": "Machine Learning, Computer Vision & High-Performance Computing",
    "location": "Palo Alto, California",
    "email": "tiepnguyen120803@gmail.com",
    "phone": "408 802-9200",
    "phone_href": "+14088029200",
    "linkedin_url": "https://www.linkedin.com/in/tiep-nguyen-6055a716b/",
    "linkedin_label": "LinkedIn",
    # Square hero photo: place an image in content/images/ (e.g. "images/profile.jpg") or use a full URL.
    # Leave as "" to show a placeholder box, or set to None to hide the image slot.
    "profile_image": "",
    "profile_image_alt": "Tiep Nguyen",
    # Resume PDF: place your PDF in content/files/ (e.g. "files/resume.pdf") or use a full URL.
    "resume_pdf": "files/Tiep_Nguyen_Resume_2026.pdf",
    "summary": (
        "Computer Science & Engineering student at UC Merced (GPA 3.74) focused on "
        "machine learning, computer vision pipelines, high-performance computing, "
        "and full-stack data engineering."
    ),
    "about_bullets": [
        "Aspiring Software Engineer interested in machine learning and computer vision.",
        "In my spare time I like to lift weights, cook for my friends and family, and play video games.",
    ],
    "interests": [
        {
            "title": "Machine Learning & CV",
            "description": "Multi-object tracking, gesture understanding, foundational models, and multimodal thermal/visual datasets.",
        },
        {
            "title": "Weightlifting",
            "description": "Staying disciplined and pushing progressive overload outside of the lab.",
        },
        {
            "title": "Cooking",
            "description": "Experimenting with recipes and cooking meals for friends and family.",
        },
        {
            "title": "Video Games",
            "description": "Unwinding with friends and exploring interactive worlds.",
        },
    ],
    "education": [
        {
            "institution": "University of California, Merced",
            "degree": "B.S. Computer Science and Engineering",
            "gpa": "3.74",
            "location": "Merced, California",
            "dates": "Aug 2022 – May 2026",
        }
    ],
}


def _normalize_tags(raw_tags):
    if not raw_tags:
        return []
    if isinstance(raw_tags, str):
        return [t.strip().lower() for t in raw_tags.split(",") if t.strip()]
    return [str(t).strip().lower() for t in raw_tags if str(t).strip()]


def load_experiences(directory="content/experiences"):
    exp_dir = Path(directory)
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


EXPERIENCES = load_experiences()
HOMEPAGE_EXPERIENCES = [
    exp for exp in EXPERIENCES if "display homepage" in exp["tags"]
]
