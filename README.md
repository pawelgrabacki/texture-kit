# texture-kit
texture-processing pipeline in python

[![TestPyPI version](https://img.shields.io/pypi/v/texture-kit?pypiBaseUrl=https://test.pypi.org&label=testpypi)](https://test.pypi.org/project/texture-kit/)

## Install

```
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ texture-kit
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

## References

- [Command Line Interface Guidelines (clig.dev)](https://clig.dev)
- [POSIX Utility Syntax Guidelines](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap12.html)
