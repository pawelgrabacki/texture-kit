"""texture-kit version: print the installed version.

Usage: texture-kit version
       texture-kit -v|--version
"""

from texture_kit.common import EXIT_OK, PROG, get_version, usage_error

SUMMARY = "print the version and exit"
USAGE = f"usage: {PROG} version\n       {PROG} -v|--version"


def run(argv: list) -> int:
    if argv:
        return usage_error(f"unexpected argument -- '{argv[0]}'", USAGE)

    print(f"{PROG} {get_version()}")
    return EXIT_OK
