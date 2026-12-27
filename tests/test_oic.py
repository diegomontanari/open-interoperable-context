import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import oic  # noqa: E402


class ContextFolder(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "context"
        oic.init(self.root)
        oic.new(self.root, "garden", "A small garden")
        self.project = self.root / "projects" / "garden"

    def assert_problem(self, text):
        with self.assertRaises(oic.ContextError) as caught:
            oic.check(self.root)
        self.assertIn(text, str(caught.exception))

    def add_memory(self, line):
        with (self.project / "memory.md").open("a", encoding="utf-8") as file:
            file.write(line + "\n")

    def test_new_folder_is_valid(self):
        oic.handoff(self.root, "garden", "codex")
        self.assertEqual(oic.check(self.root), "ok: 1 project(s)")

    def test_example_is_valid(self):
        self.assertEqual(oic.check(ROOT / "example"), "ok: 1 project(s)")

    def test_init_never_overwrites(self):
        with self.assertRaises(oic.ContextError):
            oic.init(self.root)

    def test_parallel_handoffs_do_not_collide(self):
        paths = {oic.handoff(self.root, "garden", "codex") for _ in range(3)}
        self.assertEqual(len(paths), 3)
        oic.check(self.root)

    def test_project_id_cannot_leave_the_folder(self):
        with self.assertRaises(oic.ContextError):
            oic.packet(self.root, "../garden")

    def test_memory_needs_a_source(self):
        self.add_memory("- [decided] 2026-01-02 · Plant tomatoes")
        self.assert_problem("needs a kind, a date and a source")

    def test_memory_accepts_a_sourced_entry(self):
        self.add_memory("- [decided] 2026-01-02 · Plant tomatoes (source: the person)")
        oic.check(self.root)

    def add_output(self, line):
        path = Path(oic.handoff(self.root, "garden", "codex"))
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("## Outputs\n", f"## Outputs\n\n{line}\n"), encoding="utf-8")

    def test_output_that_is_only_a_link_is_reported(self):
        self.add_output("- https://example.com/artifact/1 · the plan")
        self.assert_problem("output has no file path")

    def test_missing_output_is_reported(self):
        self.add_output("- `outputs/plan.html` · the plan")
        self.assert_problem("outputs/plan.html does not exist")
        (self.project / "outputs").mkdir()
        (self.project / "outputs" / "plan.html").write_text("plan", encoding="utf-8")
        oic.check(self.root)

    def test_unlisted_project_is_reported(self):
        (self.root / "projects.md").write_text("# Projects\n", encoding="utf-8")
        self.assert_problem("'garden' is not listed")

    def test_secret_is_reported(self):
        (self.project / "notes.md").write_text("ghp_" + "a" * 36, encoding="utf-8")
        self.assert_problem("looks like it contains a secret")

    def test_history_needs_a_manifest(self):
        (self.root / "history" / "chatgpt" / "2026-01-02").mkdir(parents=True)
        self.assert_problem("IMPORT.md is missing")

    def test_packet_skips_consolidated_handoffs(self):
        path = Path(oic.handoff(self.root, "garden", "codex"))
        self.assertIn(path.name, oic.packet(self.root, "garden"))
        text = path.read_text(encoding="utf-8").replace("status: open", "status: consolidated")
        path.write_text(text, encoding="utf-8")
        self.assertNotIn(path.name, oic.packet(self.root, "garden"))

    def test_packet_has_only_the_notes_you_name(self):
        for name in ("soil.md", "diary.md"):
            (self.root.parent / name).write_text(f"text of {name}", encoding="utf-8")
        text = oic.packet(self.root, "garden", str(self.root.parent / "soil.md"))
        self.assertIn("text of soil.md", text)
        self.assertNotIn("diary.md", text)
        self.assertNotIn(str(self.root.parent), text)

    def test_packet_refuses_a_secret(self):
        note = self.root.parent / "keys.md"
        note.write_text("ghp_" + "a" * 36, encoding="utf-8")
        with self.assertRaises(oic.ContextError):
            oic.packet(self.root, "garden", str(note))


if __name__ == "__main__":
    unittest.main()
