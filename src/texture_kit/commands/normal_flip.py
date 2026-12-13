"""texture-kit normal_flip: convert normal maps between DirectX and OpenGL.

Usage (planned): texture-kit normal_flip [-n] [-o dir] [file...]
"""

# TODO(normal_flip): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   DirectX (Unreal, 3ds Max) and OpenGL (Unity, Blender, Maya) normal maps differ
#   only in the direction of the GREEN channel (Y-). A wrong one makes surfaces
#   look lit from the wrong side.
#
# SOLUTION:
#   - Invert the G channel only: G = max_value - G. R, B and alpha stay unchanged.
#   - The operation is its own inverse, so one command handles both directions.
#   - Reuse invert_channels(img, "G") from invert.py instead of duplicating logic.
#   - Write results to the output dir (`-o`), e.g. <name>_flipped.png.
#
# EDGE CASES:
#   - 16-bit normal maps are common: use 65535 - G, not 255 - G.
#   - Image with alpha: keep alpha as-is.
#   - Grayscale input is not a normal map -> warn or refuse.
#
# TESTS:
#   - Flipping twice returns the original.
#   - Only G changes; R, B, A are identical to the input.
