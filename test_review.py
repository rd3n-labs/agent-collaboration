import json
import shutil
import tempfile
import unittest
from pathlib import Path
from review import run


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        shutil.copytree(Path(__file__).parent / "examples", self.folder, dirs_exist_ok=True)

    def test_example(self):
        self.assertFalse(run(self.folder)[0])

    def test_changed_draft(self):
        (self.folder / "draft.md").write_text("Changed")
        self.assertTrue(run(self.folder)[0])

    def test_changed_source(self):
        (self.folder / "evidence.json").write_text('{"log":"changed"}')
        self.assertTrue(run(self.folder)[0])

    def test_review(self):
        path = self.folder / "review.json"
        original = path.read_text()
        for field in ("reviewer", "risk", "source", "label", "decision", "text"):
            data = json.loads(original)
            if field == "reviewer":
                data[field] = "Writer"
            else:
                data["claims"][1][field] = ""
            path.write_text(json.dumps(data))
            self.assertTrue(run(self.folder)[0], field)
