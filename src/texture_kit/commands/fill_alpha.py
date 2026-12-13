"""texture-kit fill_alpha: set the alpha channel of PNG/TGA files to solid white or black.

Usage (planned): texture-kit fill_alpha [-c white|black] [-n] [-o dir] [file...]

Example: texture-kit fill_alpha -c white leaf.png bark.tga
         white = alpha 255 everywhere (fully opaque)
         black = alpha 0 everywhere (fully transparent)
"""

# TODO(fill_alpha): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Some engines/pipelines expect 32-bit RGBA textures, or a texture has a broken
#   or unwanted alpha channel that should be reset. Doing it by hand in an image
#   editor for many files is slow.
#
# SOLUTION:
#   - `-c white|black` (default: white): alpha value 255 or 0.
#   - Open the image, convert to "RGBA" (adds alpha if missing), then
#     img.putalpha(255 or 0). RGB channels stay unchanged.
#   - SUPPORTED FORMATS ONLY: PNG and TGA. Check Pillow's detected img.format
#     ("PNG" / "TGA"), not just the extension; skip other files with a message.
#   - Save in the same format as the input: PNG -> PNG, TGA -> TGA
#     (optionally img.save(..., compression="tga_rle") for smaller TGA files).
#   - Write to the output dir (`-o`), never overwrite the input; `-n` dry run.
#   - With no file operands: process every *.png and *.tga in the current folder
#     (like find_pngs() in alpha_to_bitmap.py - consider a shared helper).
#
# EDGE CASES:
#   - Image already has the requested solid alpha -> skip and report "already OK".
#   - Grayscale ("L") input -> becomes "LA" or "RGBA": decide and document.
#   - Palette ("P") PNGs with transparency -> convert to RGBA first.
#   - Unknown -c value -> usage error (exit 2).
#   - Extension .png but real content is something else -> trust img.format.
#
# TESTS:
#   - After `-c white` every alpha pixel is 255; after `-c black` every one is 0.
#   - RGB values are identical to the input.
#   - An RGB image without alpha gets an alpha channel.
#   - A .jpg input is rejected and no file is written.
#   - TGA input is saved as TGA.
