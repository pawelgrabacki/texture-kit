"""texture-kit invert: invert chosen channels of an image.

Usage (planned): texture-kit invert [-c channels] [-n] [-o dir] [file...]
"""

# TODO(invert): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Engines disagree on conventions: Unreal/Substance use roughness, older engines
#   use gloss (Unity calls it smoothness, often stored in ALPHA of the metallic map).
#   gloss = 1 - roughness, so converting means inverting values: 255 - v (8-bit).
#
# SOLUTION:
#   - `-c` picks channels to invert, e.g. "G", "A", "RGB" (default: RGB, or the
#     single channel of a grayscale "L" image).
#   - Split channels, invert only the chosen ones, merge back; leave the others
#     (especially alpha) untouched.
#   - Use NumPy: arr = max_value - arr, where max_value is 255 or 65535 (16-bit).
#   - Write the result to the output dir (`-o`), never overwrite the input.
#   - Keep the core as a pure function, e.g. invert_channels(img, channels) -> img,
#     so normal_flip.py can reuse it.
#
# EDGE CASES:
#   - Grayscale input ("L" / "I;16") has no R/G/B: treat it as one channel.
#   - Asking for "A" on an image without alpha -> clear error.
#   - 16-bit PNGs: Pillow support is limited, NumPy helps here.
#
# TESTS:
#   - Inverting twice returns the original image.
#   - Channels not listed in -c are unchanged.
#   - 0 -> 255 and 255 -> 0 on a tiny generated image.
