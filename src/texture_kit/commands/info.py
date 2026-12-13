"""texture-kit info: show information about the tool.

Usage: texture-kit info [-g]
"""

import getopt

from texture_kit.common import (
    EXIT_OK,
    PROG,
    get_author,
    get_homepage,
    get_version,
    usage_error,
)

SUMMARY = "show information about this tool"
USAGE = f"usage: {PROG} info [-g]"


def print_info() -> None:
    print(f"{PROG} {get_version()}")
    print("CLI toolkit for working with textures")
    print(f"author: {get_author()}")
    homepage = get_homepage()
    if homepage:
        print(homepage)


def print_second_info() -> None:
    print("info 2")


def run(argv: list) -> int:
    try:
        opts, operands = getopt.getopt(argv, "g")
    except getopt.GetoptError as err:
        return usage_error(str(err), USAGE)

    if operands:
        return usage_error(f"unexpected operand -- '{operands[0]}'", USAGE)

    flags = {opt for opt, _ in opts}
    print_info()
    if "-g" in flags:
        print_second_info()

    return EXIT_OK
