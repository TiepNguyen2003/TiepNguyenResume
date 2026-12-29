import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F403

# Set this to your production domain before publishing (no trailing slash)
SITEURL = ""
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

DELETE_OUTPUT_DIRECTORY = True
