"""texture-kit convert_8bit: convert 16-bit images to 8 bits per channel, keeping colour space.

Usage (planned): texture-kit convert_8bit [-D] [-n] [-o dir] [file...]

Example: texture-kit convert_8bit -D sky_albedo.png
         16-bit sRGB PNG -> 8-bit sRGB PNG (dithered, ICC profile kept)
"""

# TODO(convert_8bit): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   16-bit textures are twice the size, and many engines/tools only need 8 bits
#   per channel. A naive conversion can darken the image (truncation), cause
#   banding, or lose colour-space information so other tools read colours wrong.
#
# SOLUTION:
#   - Reduce PRECISION only; never convert between sRGB and linear. An sRGB albedo
#     stays sRGB, a linear data map (normal, roughness, ORM) stays linear.
#   - Scale with rounding: v8 = round(v16 / 257)   (65535 / 255 == 257 exactly).
#     NOT v16 >> 8 - that truncates and slightly darkens the image.
#   - Copy colour metadata to the output: img.info["icc_profile"], PNG sRGB /
#     gamma (gAMA) info. Pass them to save(), e.g. save(..., icc_profile=icc).
#   - `-D` optional dithering: add tiny noise (e.g. +-0.5 of an 8-bit step)
#     before rounding to hide banding in smooth gradients. Keep OFF by default:
#     data maps need exact values.
#   - Write to the output dir (`-o`), never overwrite the input; `-n` dry run.
#
# IMPORTANT PILLOW TRAP:
#   Pillow silently TRUNCATES 16-bit RGB/RGBA PNGs to 8-bit on open. Only 16-bit
#   grayscale ("I;16") keeps full precision. To round/dither colour images
#   correctly, read pixels with a library that keeps 16 bits: imageio,
#   opencv-python (cv2.IMREAD_UNCHANGED, note BGR order) or pure-Python pypng.
#   Document whichever is chosen and add it to pyproject dependencies.
#
# EDGE CASES:
#   - Already 8-bit -> skip and report "already 8-bit".
#   - Formats: mainly 16-bit PNG and TIFF; TGA is always 8-bit (nothing to do).
#   - 32-bit float (EXR/HDR) -> reject with a clear message: needs tone mapping,
#     not scaling (out of scope).
#   - Alpha channel: convert it the same way (it is linear data), never dither it.
#
# TESTS:
#   - 16-bit 0 -> 0, 65535 -> 255, 32896 -> 128 (rounding, not truncation).
#   - ICC profile bytes are identical before and after.
#   - Without -D, output equals round(v / 257) exactly.
#   - 8-bit input is skipped and not rewritten.
