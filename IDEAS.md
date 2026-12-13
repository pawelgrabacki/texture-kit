# texture-kit: roadmap and ideas

## Planned commands

Each planned command has a file in `src/texture_kit/commands/` with a `TODO(<command>)`
block describing the problem, solution, edge cases and tests.

| Round | Command | What it does |
|---|---|---|
| 1 | `invert` | Invert chosen channels (roughness <-> gloss, Unity smoothness in alpha) |
| 1 | `normal_flip` | Convert normal maps between DirectX and OpenGL (flip green) |
| 1 | `power_of_two` | Resize to square power-of-two sizes (resize / pad / crop) |
| 1 | `orm_channel_pack` | Pack AO, roughness and metallic into one ORM texture (R, G, B) |
| 1 | `albedo_check` | Mark clipped (red) and out-of-range (yellow) albedo pixels, report, exit code |
| 1 | `height_to_normal` | Generate a normal map from a height map (Sobel gradients) |
| 2 | `batch_rename` | Rename files with prefix, base name, auto-increment number and suffix |
| 2 | `fill_alpha` | Set the alpha channel of PNG/TGA files to solid white or black |
| 2 | `albedo_rgb_safe_range` | Remap albedo into 35-240 sRGB without clipping |
| 3 | `convert_8bit` | Convert 16-bit images to 8-bit, keeping the colour space |
| 3 | `compress` | Reduce file size (lossless PNG, optional WebP/JPEG) with a size report |

## Foundations

- [ ] pytest test suite
- [ ] GitHub Actions CI (ruff + pytest on several Python versions)
- [ ] Shared helpers module (find images, load, save to output dir, dry run)
- [ ] Shared PBR constants (albedo limits 35 / 240) for `albedo_check` and `albedo_rgb_safe_range`
- [ ] README examples with before/after images

## Ideas backlog

Not planned yet; candidates for later rounds.

### Validation
- `normal_check` - vector length ~1, blue never below 128, guess DirectX vs OpenGL
- `metallic_check` - mark grey (non 0/1) metallic areas
- `naming_check` - validate names against a convention (`T_` prefix, `_D` / `_N` / `_ORM` suffix), exit 1 on failure
- `size_report` - list oversized, non power-of-two or unnecessary 16-bit textures

### Generation
- `channel_split` - unpack an ORM (or any packed) texture into grayscale maps
- `mipmap_preview` - all mip levels side by side

### Tiling
- `tile_check` - offset by half / 3x3 tiled preview to reveal seams
- `make_seamless` - blend edges so the texture tiles

### Workflow
- `atlas` - pack many textures into one atlas + JSON with coordinates (rectangle packing)
- `duplicates` - find identical textures by hashing pixels
- `contact_sheet` - thumbnail grid of a folder
- `convert` - batch format conversion (TGA <-> PNG)
- `unity_mask_pack` - Unity HDRP mask map (R metallic, G AO, B detail, A smoothness)

### Whole-kit features
- Recursive mode (`-r`) for subfolders
- Parallel processing (`concurrent.futures`) with progress output
- Config file (`texture-kit.toml`) for project-wide defaults
- Pipeline / preset mode: run several commands in order from a config file
