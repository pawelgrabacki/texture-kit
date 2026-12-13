"""texture-kit height_to_normal: generate a normal map from a grayscale height map.

Usage (planned): texture-kit height_to_normal [-s strength] [-f gl|dx] [-w] [-n] [-o dir] [file...]

Example: texture-kit height_to_normal -s 2.0 -f dx rock_H.png
         rock_H.png -> normals/rock_H_normal.png (DirectX convention)
"""

# TODO(height_to_normal): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Many textures have a height (bump) map but no normal map, and engines need
#   normal maps for lighting detail. Creating them needs slope (gradient) maths.
#
# SOLUTION:
#   - Load height as grayscale, convert to a float NumPy array in 0..1
#     (use 16-bit input at full precision if available - see convert_8bit notes).
#   - Gradients with a SOBEL filter (3x3 kernels), x and y:
#       Kx = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]],  Ky = Kx transposed
#     Implement with NumPy array slicing / np.roll (no SciPy needed) - a good
#     place to show vectorised code instead of Python loops.
#   - Build the vector per pixel:  n = (-dx * strength, -dy * strength, 1)
#     then NORMALIZE: n / sqrt(nx^2 + ny^2 + nz^2).
#   - Map -1..1 to 0..255:  rgb = (n * 0.5 + 0.5) * 255, round, uint8.
#   - `-s strength` (default 1.0): how strong the bumps look.
#   - `-f gl|dx` (default gl): DirectX flips the green channel - reuse
#     invert_channels(img, "G") from invert.py / normal_flip.py.
#   - `-w` wrap edges: sample across borders (np.roll does this naturally) so
#     tileable height maps stay tileable; otherwise clamp edges (np.pad "edge").
#   - Output name <name>_normal.png in the output dir (`-o`, default "normals").
#
# EDGE CASES:
#   - RGB height map -> convert to grayscale first.
#   - Height map with alpha -> ignore alpha.
#   - Image smaller than 3x3 -> error.
#   - Normal maps are LINEAR data: no sRGB conversion, document "import with sRGB off".
#
# TESTS:
#   - Flat height map -> every pixel (128, 128, 255).
#   - Ramp rising to the right -> R below 128 (or above, per convention) everywhere
#     inside the image; check the sign matches GL convention.
#   - All decoded vectors have length ~1 (tolerance for 8-bit rounding).
#   - `-f dx` output differs from `-f gl` only in the G channel (G_dx = 255 - G_gl).
#   - With `-w`, a tileable input gives matching left/right edges.
