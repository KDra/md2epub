"""Smoke test of the installed wheel: `python python/test_md2format.py`."""

import pathlib
import subprocess
import sys
import tempfile
import zipfile

import md2format

fixtures = pathlib.Path(__file__).parent.parent / "tests" / "fixtures"

with tempfile.TemporaryDirectory() as tmp:
    out = pathlib.Path(tmp) / "book.epub"
    result = md2format.run(
        fixtures / "linked" / "a.md",
        output=out,
        author=["A", "B"],
        split_level=2,
        grayscale=True,
        offline=True,
        follow_links=False,
        cover=None,
    )
    assert "wrote" in result.stderr, result.stderr
    assert zipfile.ZipFile(out).read("mimetype") == b"application/epub+zip"

    try:
        md2format.run(pathlib.Path(tmp) / "missing.md")
    except subprocess.CalledProcessError as e:
        assert "error" in e.stderr, e.stderr
    else:
        raise AssertionError("a missing input must fail")

assert subprocess.call([sys.executable, "-m", "md2format", "--version"]) == 0
print("ok")
