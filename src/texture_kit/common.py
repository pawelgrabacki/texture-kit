"""Values and helpers shared by the dispatcher and all commands."""

import sys
from importlib.metadata import PackageNotFoundError, version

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


def usage_error(message: str, usage: str) -> int:
    """Print an error and the usage line to stderr; return the usage exit status."""
    print(f"{PROG}: {message}", file=sys.stderr)
    print(usage, file=sys.stderr)
    return EXIT_USAGE
