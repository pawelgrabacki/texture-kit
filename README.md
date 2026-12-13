# tex-kit
texture-processing pipeline in python

[testpypi](https://test.pypi.org/project/texture-kit/)

## Install

```
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ texture-kit
```

## Usage

```
texture-kit -h                       # help
texture-kit -i                       # tool info
texture-kit -a                       # alpha masks for every PNG in the current folder -> masks/
texture-kit -a -o out a.png b.png    # alpha masks for chosen files -> out/
```

`-a` and `-i` are shortcuts for the `alpha_to_bitmap` and `info` commands.

## References

- [Command Line Interface Guidelines (clig.dev)](https://clig.dev)
- [POSIX Utility Syntax Guidelines](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap12.html)
