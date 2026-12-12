"""POSIX-style command-line interface for texture-kit.

Usage: texture-kit [-i]
"""

import getopt
import sys
from importlib.metadata import PackageNotFoundError, version

PROG = "texture-kit"
DIST_NAME = "texture-kit-pawel-test"
USAGE = f"usage: {PROG} [-i]"

# Exit statuses: 0 success, 2 usage error (common convention).
EXIT_OK = 0
EXIT_USAGE = 2


def get_version() -> str:
    try:
        return version(DIST_NAME)
    except PackageNotFoundError:
        return "unknown"


def print_info() -> None:
    print(f"{PROG} {get_version()}")
    print("CLI toolkit for working with textures")


def main(argv=None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    try:
        opts, operands = getopt.getopt(argv, "i")
    except getopt.GetoptError as err:
        print(f"{PROG}: {err}", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return EXIT_USAGE

    if operands:
        print(f"{PROG}: unexpected operand -- '{operands[0]}'", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        return EXIT_USAGE

    if not opts:
        print(USAGE)
        return EXIT_OK

    flags = {opt for opt, _ in opts}
    if "-i" in flags:
        print_info()

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
