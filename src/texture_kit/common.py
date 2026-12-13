"""Values and helpers shared by the dispatcher and all commands."""

import sys
from importlib.metadata import PackageNotFoundError, metadata, version

PROG = "texture-kit"
DIST_NAME = "texture-kit"

# Exit statuses: 0 success, 1 failure, 2 usage error (common convention).
EXIT_OK = 0
EXIT_FAILURE = 1
EXIT_USAGE = 2


def get_version() -> str:
    try:
        return version(DIST_NAME)
    except PackageNotFoundError:
        return "unknown"


def get_author() -> str:
    """Author name(s) from the installed package metadata, or "unknown"."""
    try:
        meta = metadata(DIST_NAME)
    except PackageNotFoundError:
        return "unknown"
    if meta.get("Author"):
        return meta["Author"]
    # With an email in pyproject, the name is stored as "Name <email>".
    if meta.get("Author-email"):
        return ", ".join(a.split("<")[0].strip() for a in meta["Author-email"].split(","))
    return "unknown"


def get_homepage() -> str:
    """The Homepage project URL from the installed package metadata, or ""."""
    try:
        urls = metadata(DIST_NAME).get_all("Project-URL") or []
    except PackageNotFoundError:
        return ""
    for entry in urls:
        label, _, url = entry.partition(",")
        if label.strip().lower() == "homepage":
            return url.strip()
    return ""


def usage_error(message: str, usage: str) -> int:
    """Print an error and the usage line to stderr; return the usage exit status."""
    print(f"{PROG}: {message}", file=sys.stderr)
    print(usage, file=sys.stderr)
    return EXIT_USAGE
