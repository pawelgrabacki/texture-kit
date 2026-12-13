"""POSIX-style command-line interface for texture-kit.

Usage: texture-kit [-h] command [argument...]
       texture-kit -a|-i [argument...]

The dispatcher only finds the command; each command parses its own options.
"""

import getopt
import sys

from texture_kit.commands import COMMANDS
from texture_kit.common import EXIT_OK, PROG, usage_error

USAGE = f"usage: {PROG} [-h] command [argument...]\n       {PROG} -a|-i [argument...]"

# Shortcut switches: `texture-kit -X args...` is the same as `texture-kit command args...`.
SHORTCUTS = {
    "-a": "alpha_to_bitmap",
    "-i": "info",
}


def print_help() -> None:
    print(USAGE)
    print()
    print("options:")
    print("  -h  show this help")
    for switch, name in SHORTCUTS.items():
        print(f"  {switch}  same as '{name}'")
    print()
    print("commands:")
    width = max(len(name) for name in COMMANDS)
    for name, module in COMMANDS.items():
        print(f"  {name:<{width}}  {module.SUMMARY}")


def main(argv=None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    # A shortcut switch hands everything after it to its command unchanged,
    # so the command's own options (e.g. -a -o out) still work.
    if argv and argv[0] in SHORTCUTS:
        return COMMANDS[SHORTCUTS[argv[0]]].run(argv[1:])

    # getopt stops at the first operand (POSIX behaviour), so the command's
    # own options are left untouched in `rest`.
    try:
        opts, rest = getopt.getopt(argv, "h")
    except getopt.GetoptError as err:
        return usage_error(str(err), USAGE)

    if opts or not rest:
        print_help()
        return EXIT_OK

    name, command_args = rest[0], rest[1:]
    command = COMMANDS.get(name)
    if command is None:
        return usage_error(f"unknown command -- '{name}'", USAGE)

    return command.run(command_args)


if __name__ == "__main__":
    sys.exit(main())
