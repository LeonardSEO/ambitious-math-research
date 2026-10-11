import contextlib
import hashlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from package import package, ROOT
from validate import validate


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "source"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv", "dist"))

    def test_archive_is_contained_complete_and_excludes_development_files(self):
        (self.root / ".env").write_text("fixture secret must stay outside archive")
        (self.root / "private-receipt.json").write_text('{"fixture": true}')
        with contextlib.redirect_stdout(io.StringIO()):
            archive, checksum = package(self.root, self.base / "release")
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
            self.assertTrue(all(n.startswith("ambitious-math-research/") for n in names))
            self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 8)
            self.assertIn("ambitious-math-research/.codex-plugin/plugin.json", names)
            self.assertFalse(any(".env" in n or "private-receipt" in n or "/tests/" in n or "/.github/" in n for n in names))
            self.assertEqual(z.read("ambitious-math-research/plugin.json"), (self.root / "plugin.json").read_bytes())
        self.assertEqual(checksum.read_text(), f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n")

    def test_rejects_symlink_outside_package(self):
        outside = self.base / "outside.txt"
        outside.write_text("not part of package")
        (self.root / "assets/leak.txt").symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "Symlinks"):
            package(self.root, self.base / "release")

    def test_rejects_output_inside_source(self):
        with self.assertRaisesRegex(ValueError, "outside"):
            package(self.root, self.root / "dist")

    def test_mismatched_compatibility_version_fails(self):
        p = self.root / ".codex-plugin/plugin.json"
        data = json.loads(p.read_text())
        data["version"] = "0.1.0"
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "version"):
            validate(self.root)

    def test_broken_skill_reference_fails(self):
        p = self.root / "skills/lean-formalization/SKILL.md"
        p.write_text(p.read_text() + "\n[Required reference](../../references/missing.md)\n")
        with self.assertRaisesRegex(ValueError, "Broken reference"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
