"""texture-kit compress: reduce texture file size.

Usage (planned): texture-kit compress [-f png|webp|jpg] [-q quality] [-n] [-o dir] [file...]
"""

# TODO(compress): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Textures take a lot of disk and repository space. Many PNGs are saved with
#   weak compression; some could use lossy formats safely, but not all of them.
#
# SOLUTION:
#   - Default: lossless PNG re-save with optimize=True, compress_level=9.
#   - `-f webp|jpg` with `-q quality` for lossy output (WebP also has lossless).
#   - Print a size report per file and a total:
#       rock.png: 12.4 MB -> 7.1 MB (-43%)
#   - Skip writing if the result is not smaller.
#
# EDGE CASES:
#   - JPEG has no alpha: refuse, or flatten onto a background colour with a warning.
#   - Lossy compression on normal maps / masks breaks lighting: warn or refuse
#     (detect by name suffix like _N, _normal, _mask, or a --force flag).
#   - Stretch goal: DDS / BC formats (Pillow write support is limited).
#
# TESTS:
#   - Lossless output decodes to identical pixels.
#   - Size report numbers are correct (use a helper that formats bytes).
#   - JPEG + alpha input is handled as designed.
