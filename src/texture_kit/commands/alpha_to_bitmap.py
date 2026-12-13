"""texture-kit alpha_to_bitmap: extract the alpha channel of PNGs as mask images.

Usage: texture-kit alpha_to_bitmap [-o dir] [file...]

Each input PNG gets a grayscale mask <name>_mask.png written to the output
directory (default: masks). With no file operands, every *.png in the
current directory is processed.
"""

import getopt
import os
import sys

from texture_kit.common import EXIT_FAILURE, EXIT_OK, PROG, usage_error

SUMMARY = "extract the alpha channel of PNG files as mask images"
USAGE = f"usage: {PROG} alpha_to_bitmap [-o dir] [file...]"

DEFAULT_OUT_DIR = "masks"


def find_pngs(directory: str = ".") -> list:
    return sorted(
        f
        for f in os.listdir(directory)
        if f.lower().endswith(".png") and os.path.isfile(os.path.join(directory, f))
    )


def extract_mask(path: str, out_dir: str) -> str:
    """Save the alpha channel of `path` into `out_dir`; return the output path."""
    from PIL import Image  # imported here so other commands work without Pillow

    with Image.open(path) as img:
        alpha = img.convert("RGBA").getchannel("A")
    name, _ = os.path.splitext(os.path.basename(path))
    out_path = os.path.join(out_dir, f"{name}_mask.png")
    alpha.save(out_path)
    return out_path


def run(argv: list) -> int:
    try:
        opts, files = getopt.getopt(argv, "o:")
    except getopt.GetoptError as err:
        return usage_error(str(err), USAGE)

    out_dir = DEFAULT_OUT_DIR
    for opt, value in opts:
        if opt == "-o":
            out_dir = value

    if not files:
        files = find_pngs()
        if not files:
            print(f"{PROG}: no PNG files found", file=sys.stderr)
            return EXIT_FAILURE

    os.makedirs(out_dir, exist_ok=True)

    status = EXIT_OK
    for path in files:
        try:
            out_path = extract_mask(path, out_dir)
        except OSError as err:
            print(f"{PROG}: {path}: {err}", file=sys.stderr)
            status = EXIT_FAILURE
            continue
        print(f"{path} -> {out_path}")

    return status
