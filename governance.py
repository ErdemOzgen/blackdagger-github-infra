"""Offline catalog verification. Never parse a job as executable configuration."""

from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).parent


def inventory(root=ROOT):
    rows = {}
    for folder in ("archive/jobs", "github-yamls"):
        files = sorted((root / folder).glob("*.y*ml"))
        if len(files) != 15:
            raise ValueError("COUNT")
        for f in files:
            if f.is_symlink():
                raise ValueError("SYMLINK")
            rows[f.relative_to(root).as_posix()] = sha256(f.read_bytes()).hexdigest()
    return [
        {"name": k, "sha256": v, "state": "retired"} for k, v in sorted(rows.items())
    ]


def verify(rows, root=ROOT):
    if any((root / ".github/workflows").glob("*")):
        raise ValueError("ACTIVE")
    if len({r["name"].lower() for r in rows}) != len(rows):
        raise ValueError("DUPLICATE")
    if rows != inventory(root):
        raise ValueError("MISMATCH")


if __name__ == "__main__":
    verify(json.loads((ROOT / "catalog.json").read_text()))
