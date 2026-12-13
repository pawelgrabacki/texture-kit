"""Registry of texture-kit subcommands.

To add a command: create a module here with SUMMARY, USAGE and run(argv),
then add it to COMMANDS below.
"""

from texture_kit.commands import alpha_to_bitmap, info, version

COMMANDS = {
    "info": info,
    "alpha_to_bitmap": alpha_to_bitmap,
    "version": version,
}
