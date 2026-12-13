"""texture-kit albedo_rgb_safe_range: remap albedo into a PBR-safe sRGB range.

Usage (planned): texture-kit albedo_rgb_safe_range [--min 35] [--max 240] [-n] [-o dir] [file...]
"""

# TODO(albedo_rgb_safe_range): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   PBR guidelines: non-metal albedo should stay roughly within 35-240 sRGB,
#   because nothing real is pure black or pure white. Values outside break
#   lighting. Clamping (cutting values) destroys detail in darks and highlights.
#
# SOLUTION:
#   - REMAP, do not clamp: squeeze the image's range into [min, max].
#       out = min + (v - lo) * (max - min) / (hi - lo)
#   - lo/hi = the image's own range, measured with percentiles (e.g. 0.5% and
#     99.5%) so a few stray pixels don't force a big change.
#   - Only remap if the image is out of range; valid images stay untouched.
#   - Scale by LUMINANCE, not per channel, to keep hue and saturation.
#   - Work directly on sRGB values (the guideline is defined in sRGB);
#     document this in the docstring.
#   - `-n` (dry run): only report "min 12, max 251 -> out of range".
#
# EDGE CASES:
#   - Metals are legitimately bright (~180-255): --min/--max make it configurable.
#   - Alpha channel stays unchanged.
#   - Flat image (lo == hi): avoid division by zero.
#
# TESTS:
#   - Output min/max are within [min, max].
#   - An image already in range is unchanged.
#   - Pixel order is preserved (darker stays darker), i.e. no clipping.
