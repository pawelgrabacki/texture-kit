"""texture-kit orm_channel_pack: pack AO, roughness and metallic into one ORM texture.

Usage (planned): texture-kit orm_channel_pack [-a ao] [-r roughness | -g gloss] [-m metallic]
                                              [-b base_name] [-n] [-o dir]
"""

# TODO(orm_channel_pack): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Engines (Unreal, glTF) expect AO, roughness and metallic packed in one texture
#   to save memory and texture samples. Artists usually export them separately.
#   ORM standard: R = Occlusion, G = Roughness, B = Metallic.
#
# SOLUTION:
#   - Options: -a ao, -r roughness, -m metallic (-o stays the output dir, as in
#     the other commands).
#   - Load each as grayscale "L", then Image.merge("RGB", (ao, rough, metal)).
#   - Missing map -> constant fill: AO = 255 (white), metallic = 0 (black),
#     roughness = configurable default.
#   - `-g gloss.png`: invert on the fly using the helper from invert.py.
#   - Output name like <base>_ORM.png.
#
# EDGE CASES:
#   - Inputs of different sizes -> error by default (optionally resize to largest).
#   - "Grayscale" maps saved as RGB -> convert to L (decide: luminance or R only).
#   - No inputs at all -> usage error.
#   - ORM is linear data: no colour conversion; the README should say to import
#     it with sRGB OFF in the engine.
#
# TESTS:
#   - Each channel of the output equals the matching input.
#   - Missing maps get the correct constant.
#   - Size mismatch raises a clear error.
#
# LATER: unity_mask_pack (R metallic, G AO, B detail, A smoothness) sharing helpers.
