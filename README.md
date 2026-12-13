# texture-kit
texture-processing pipeline in python

[![PyPI version](https://img.shields.io/pypi/v/texture-kit)](https://pypi.org/project/texture-kit/)

## Install

```
pip install texture-kit
```

## Usage

```
texture-kit -h                       # help
texture-kit -v                       # version (also --version)
texture-kit -i                       # tool info (version, author, homepage)
texture-kit -a                       # alpha masks for every PNG in the current folder -> masks/
texture-kit -a -o out a.png b.png    # alpha masks for chosen files -> out/
```

`-a`, `-i` and `-v` are shortcuts for the `alpha_to_bitmap`, `info` and `version` commands.

## Roadmap

More commands are planned: normal map conversion, power-of-two resizing, ORM channel packing,
albedo validation and more. See [IDEAS.md](https://github.com/pawelgrabacki/texture-kit/blob/main/IDEAS.md)
for the roadmap and ideas backlog.

## References

- [Command Line Interface Guidelines (clig.dev)](https://clig.dev)
- [POSIX Utility Syntax Guidelines](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap12.html)
