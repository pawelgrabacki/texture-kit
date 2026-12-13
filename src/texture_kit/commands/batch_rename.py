"""texture-kit batch_rename: rename files with prefix, base name, number and suffix.

Usage (planned): texture-kit batch_rename [-p prefix] [-b base] [-s suffix]
                                          [-i start] [-d digits] [-n] [file...]

Example: texture-kit batch_rename -p T_ -b Rock -s _D *.png
         stone1.png -> T_Rock_001_D.png
"""

# TODO(batch_rename): implement this command, then register it in commands/__init__.py
#
# PROBLEM:
#   Exported textures have messy names (stone1.png, Untitled-3.png...). Engines
#   and teams use conventions like T_<Name>_<Number>_<Type> (Unreal style:
#   _D albedo, _N normal, _ORM packed). Renaming by hand is slow and error-prone,
#   and a careless rename tool can overwrite and lose files.
#
# SOLUTION:
#   - Build new name: f"{prefix}{base}_{number:0{digits}d}{suffix}{ext}",
#     keeping the original extension.
#   - Options: -p prefix, -b base, -s suffix, -i start number (default 1),
#     -d zero-padding digits (default 3), -n dry run (only print old -> new).
#   - NATURAL SORT inputs first: stone1, stone2, stone10 (not stone1, stone10, stone2).
#   - PLAN FIRST, THEN RENAME: compute every old -> new pair, validate them all,
#     only then touch the disk (all or nothing).
#   - Collisions: if a target exists and is not part of the batch -> refuse.
#     For names swapping inside the batch, rename in two steps through
#     temporary names.
#
# EDGE CASES:
#   - Two inputs mapping to the same name (duplicates) -> refuse.
#   - Input file missing -> error before anything is renamed.
#   - Files in different folders: rename within each file's own folder.
#
# TESTS (use pytest tmp_path):
#   - Natural sort order is correct.
#   - Dry run changes nothing on disk.
#   - Collision with an existing file is refused and no file was renamed.
#   - Swap case (a -> b, b -> a) works.
#
# OPTIONAL: write an undo log (CSV/JSON old -> new) and add --undo.
