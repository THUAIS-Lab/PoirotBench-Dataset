"""End-to-end checks for the contributor workflow. Uses only the bundled example."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

KIT = Path(__file__).resolve().parents[1] / "contributing"


class PreparePR(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.task = self.root / "candidate"
        self.zip = self.root / "gates.zip"
        self.dest = self.root / "submissions/gates"
        shutil.copytree(KIT / "example", self.task)

    def cli(self, *args, fails=False):
        p = subprocess.run([sys.executable, "-B", KIT / "check_task.py", *args],
                           cwd=self.root, capture_output=True, text=True)
        self.assertEqual(p.returncode, int(fails), p.stdout + p.stderr)
        self.assertNotIn("Traceback", p.stderr)
        return p.stderr

    def test_only_review_files(self):
        self.cli("pack", self.task)
        self.cli("prepare-pr", self.zip)
        keep = {"task.json", "tasks/gates.md", "grading/gates/score.py",
                "grading/gates/examples.json", "inputs/gates/G01/prompt.txt",
                "ground_truth/gates/G01/answer.json", "ground_truth/gates/G01/answer.txt"}
        files = {p.relative_to(self.dest).as_posix() for p in self.dest.rglob("*") if p.is_file()}
        self.assertEqual(files, keep | {"archive.sha256"})
        for name in keep:
            self.assertEqual((self.dest / name).read_bytes(), (self.task / name).read_bytes())
        self.assertEqual((self.dest / "archive.sha256").read_text().strip(),
                         hashlib.sha256(self.zip.read_bytes()).hexdigest())
        self.assertIn("exists", self.cli("prepare-pr", self.zip, fails=True))

    def test_translation_and_custom_family(self):
        path = self.task / "task.json"
        meta = json.loads(path.read_text())
        meta["category"] = "causal reasoning"
        meta["cases"][0]["prompt_language"] = "zh"
        path.write_text(json.dumps(meta))
        en = self.task / "prompts/en/gates/G01.txt"
        en.parent.mkdir(parents=True)
        original = self.task / "inputs/gates/G01/prompt.txt"
        shutil.copyfile(original, en)
        original.write_text("求小车的速度和行驶方向。", encoding="utf-8")
        self.cli("pack", self.task)
        self.cli("prepare-pr", self.zip)
        for f in [path, original, en]:
            self.assertEqual((self.dest / f.relative_to(self.task)).read_bytes(), f.read_bytes())

    def test_invalid_archive_leaves_no_draft(self):
        self.cli("pack", self.task)
        with zipfile.ZipFile(self.zip, "a") as z:
            z.writestr("extra.txt", "undeclared")
        self.cli("prepare-pr", self.zip, fails=True)
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()
