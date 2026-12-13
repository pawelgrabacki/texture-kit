"""texture-kit power_of_two: resize textures to square power-of-two sizes.

Usage (planned): texture-kit power_of_two [-m resize|pad|crop] [-s size] [-n] [-o dir] [file...]
"""

# TODO(power_of_two): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Engines and GPUs prefer square, power-of-two textures (256, 512, 1024, 2048...)
#   for mipmaps and compression. Source images are often 1000x750 or similar.
#   Note: power of two (512, 1024) is not the same as a multiple of 2 (1000).
#
# SOLUTION:
#   - Pure helper next_pow2(n) -> int: smallest power of two >= n.
#     Optionally a nearest_pow2(n) variant.
#   - Target size: next_pow2(max(width, height)), or forced with `-s 1024`.
#   - Mode `-m` for non-square images:
#       resize: stretch to size x size
#       pad:    scale to fit, fill the rest (transparent or a chosen colour)
#       crop:   scale to fill, cut the overflow (centered)
#   - Resampling: LANCZOS by default, NEAREST option for pixel art and masks.
#
# EDGE CASES:
#   - Already square and power of two -> skip (report "already OK").
#   - Size 0 or a non power-of-two `-s` value -> usage error.
#   - Pad mode on an image without alpha -> need a fill colour.
#
# TESTS:
#   - next_pow2: 1 -> 1, 3 -> 4, 1000 -> 1024, 1024 -> 1024.
#   - Each mode outputs exactly size x size.
