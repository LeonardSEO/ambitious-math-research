"""Build the standalone plugin archive outside the source tree."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATHS = ("plugin.json", ".codex-plugin", "skills", "references", "templates", "assets", "README.md", "LICENSE", "CHANGELOG.md", "docs")


def package(root, output_dir):
    root, output_dir = Path(root).resolve(), Path(output_dir).resolve()
    if output_dir.is_relative_to(root):
        raise ValueError("The archive output must be outside the plugin directory")
    manifest = json.loads((root / "plugin.json").read_text())
    name, version = manifest["name"], manifest["version"]
    if name != "ambitious-math-research" or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Unexpected package identity or version")
    files = []
    for entry in PACKAGE_PATHS:
        path = root / entry
        if not path.exists() or path.is_symlink():
            raise ValueError(f"Missing or symlinked package component: {entry}")
        for item in ([path] if path.is_file() else sorted(path.rglob("*"))):
            if item.is_symlink():
                raise ValueError(f"Symlinks are not packaged: {item.relative_to(root)}")
            if item.is_file() and not any(p in {"__pycache__", ".DS_Store"} for p in item.parts):
                files.append(item)
    output_dir.mkdir(parents=True, exist_ok=True)
    archive = output_dir / f"{name}-v{version}.zip"
    checksum = output_dir / "SHA256SUMS"
    if archive.exists() or checksum.exists():
        raise FileExistsError("Release output already exists; use a fresh output directory")
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for item in sorted(files):
            info = zipfile.ZipInfo(f"{name}/{item.relative_to(root).as_posix()}")
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, item.read_bytes())
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError("Archive CRC failed")
        for item in files:
            if z.read(f"{name}/{item.relative_to(root).as_posix()}") != item.read_bytes():
                raise ValueError("Archived source differs")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum.write_text(f"{digest}  {archive.name}\n")
    print(f"PACKAGED: {len(files)} files; {archive}")
    return archive, checksum


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    package(ROOT, args.output_dir)
