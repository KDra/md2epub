"""Python interface to the `md2format` command-line tool shipped in this wheel.

    import md2format
    md2format.run("notes.md", output="notes.epub", notes="end", grayscale=True)
    md2format.run("publish", "notes.md", url="https://wiki.example.com", space="DOCS")
"""

import os
import shutil
import subprocess
import sysconfig

__all__ = ["find_bin", "run"]


def find_bin():
    """Path of the `md2format` executable installed with this package."""
    exe = "md2format" + sysconfig.get_config_var("EXE")
    for scheme in (None, f"{os.name}_user"):  # this environment, then `pip install --user`
        path = os.path.join(sysconfig.get_path("scripts", *filter(None, [scheme])), exe)
        if os.path.isfile(path):
            return path
    found = shutil.which("md2format")
    if found:
        return found
    raise FileNotFoundError("the md2format executable was not found; reinstall md2format")


def run(*args, check=True, capture_output=True, **options):
    """Run `md2format ARGS... OPTIONS...` and return the `subprocess.CompletedProcess`.

    Positional arguments are inputs (or a subcommand and its arguments). Keyword
    options are the command's long flags with `_` for `-`: `split_level=2` is
    `--split-level 2`, `grayscale=True` is `--grayscale`, `grayscale=False` is
    `--no-grayscale`, `author=["A", "B"]` repeats the flag, and `None` is left out.

    Raises `subprocess.CalledProcessError` on failure (its `stderr` has the
    message) unless `check=False`. Warnings are in the result's `stderr`.
    """
    cmd = [find_bin(), *map(os.fspath, args)]
    for key, value in options.items():
        flag = key.replace("_", "-")
        if value is None:
            continue
        if isinstance(value, bool):
            cmd.append(f"--{flag}" if value else f"--no-{flag}")
            continue
        for item in value if isinstance(value, (list, tuple)) else [value]:
            cmd += [f"--{flag}", os.fspath(item) if isinstance(item, os.PathLike) else str(item)]
    return subprocess.run(cmd, check=check, capture_output=capture_output, text=True)
