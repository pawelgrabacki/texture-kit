"""texture-kit albedo_check: find and mark clipped / out-of-range albedo pixels.

Usage (planned): texture-kit albedo_check [--min 35] [--max 240] [--clip-only]
                                          [-n] [-o dir] [file...]

Example: texture-kit albedo_check rock_D.png
         rock_D.png: clipped 0.8% (black 0.2%, white 0.6%), out of range 12.4%
         -> checks/rock_D_check.png (problem areas marked in colour)
"""

# TODO(albedo_check): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Albedo textures often contain pure black/white (clipped) areas or values
#   outside the PBR-safe sRGB range (~35-240). They are hard to spot by eye and
#   break lighting in the engine. This tool CHECKS and SHOWS the problems;
#   albedo_rgb_safe_range.py FIXES them.
#
# SOLUTION:
#   - Load as RGB(A), convert to a NumPy array.
#   - Two problem levels, as boolean masks:
#       HARD CLIPPED:  any channel == 0 or == 255     -> mark RED
#       OUT OF RANGE:  luminance < min or > max       -> mark YELLOW
#                      (or BLUE for too dark, YELLOW for too bright)
#     e.g. clipped = ((arr == 0) | (arr == 255)).any(axis=-1)
#     Luminance (sRGB values): 0.2126 R + 0.7152 G + 0.0722 B.
#   - Red wins where both apply. `--clip-only` marks only red.
#   - Overlay output: original converted to grayscale and darkened, coloured
#     marks on top -> <name>_check.png in the output dir (`-o`, default "checks").
#   - Print a text report per file with percentages of each problem.
#   - `-n`: only print the report, do not write images.
#   - EXIT CODE: 0 = all clean, 1 = problems found (usable in CI / pre-commit).
#
# SHARED WITH albedo_rgb_safe_range.py:
#   - Keep the 35 / 240 defaults in ONE place (common.py or a new pbr.py) and
#     use the same --min / --max options in both commands.
#
# EDGE CASES:
#   - Ignore pixels with alpha == 0 (invisible) - in masks and in percentages.
#   - Grayscale input: luminance == the value itself.
#   - 16-bit input: clipping means 0 / 65535; scale thresholds (or convert first).
#   - Metals are legitimately bright: --max lets the user raise the limit.
#
# TESTS:
#   - Generated image with known pixels: 0 -> red, 20 -> yellow/blue,
#     128 -> unmarked, 250 -> yellow, 255 -> red.
#   - Reported percentages match the pixel counts.
#   - Exit code 0 for a clean image, 1 for a bad one.
#   - Fully transparent pixels are never counted.
