import json, os, pathlib, subprocess, sys, tempfile, unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "progress.py"


class Progress(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = pathlib.Path(self.tmp.name) / "pc"
        self.file = self.home / "progress.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self, *args, day="2026-12-01", ok=True):
        env = {**os.environ, "PROMPT_COACH_HOME": str(self.home), "PROMPT_COACH_TODAY": day}
        r = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def level(self, skill, day="2026-12-01"):
        return json.loads(self.run_it("show", "--json", day=day))["skills"][skill]["level"]

    def test_new_user_starts_empty_and_show_writes_nothing(self):
        self.assertIn("No progress yet", self.run_it("show"))
        self.assertFalse(self.file.exists())

    def test_first_try_pass_raises_and_miss_lowers_but_not_below_one(self):
        self.run_it("add", "--kind", "first", "--task", "a", "goal=pass")
        self.run_it("add", "--kind", "drill", "--task", "b", "goal=pass", "done=miss")
        self.assertEqual((self.level("goal"), self.level("done")), (3, 1))
        self.run_it("add", "--kind", "first", "--task", "c", "goal=miss")
        self.run_it("add", "--kind", "first", "--task", "d", "goal=miss")
        self.assertEqual(self.level("goal"), 1)

    def test_first_ever_pass_shows_more_than_a_miss(self):
        self.run_it("add", "--kind", "drill", "--task", "a", "goal=pass", "done=miss")
        self.assertEqual((self.level("goal"), self.level("done")), (2, 1))

    def test_rewrites_after_hints_never_raise_past_one(self):
        for i in range(4):
            self.run_it("add", "--kind", "rewrite", "--task", str(i), "proof=pass")
        self.assertEqual(self.level("proof"), 1)

    def test_one_good_day_stops_at_three(self):
        for i in range(8):
            self.run_it("add", "--kind", "drill", "--task", str(i), "goal=pass")
        self.assertEqual(self.level("goal"), 3)
        self.run_it("add", "--kind", "drill", "--task", "x", "goal=pass", day="2026-12-02")
        self.assertEqual(self.level("goal"), 4)
        self.run_it("add", "--kind", "drill", "--task", "y", "goal=pass", day="2026-12-02")
        self.assertEqual(self.level("goal"), 4)
        self.run_it("add", "--kind", "drill", "--task", "z", "goal=pass", day="2026-12-03")
        self.assertEqual(self.level("goal"), 5)

    def test_old_skills_become_due_and_focus_prefers_weakest(self):
        self.run_it("add", "--kind", "first", "--task", "a", "goal=pass", "done=miss")
        self.assertIn("Work on next: Done", self.run_it("show"))
        self.run_it("add", "--kind", "first", "--task", "b", "goal=pass")
        d = json.loads(self.run_it("show", "--json", day="2026-12-20"))
        self.assertEqual(d["due"], ["goal"])  # weak and untried skills aren't re-tests

    def test_used_drills_and_notes_are_remembered(self):
        self.run_it("add", "--kind", "drill", "--task", "streak bug", "--example", "7.2 Mid-project: a bug report",
                    "--note", "forgets to ask for proof", "proof=miss")
        out = self.run_it("show")
        self.assertIn("7.2 Mid-project: a bug report", out)
        self.assertIn("forgets to ask for proof", out)

    def test_bad_input_is_rejected_without_saving(self):
        for args in (["goal=great"], ["speed=pass"], []):
            self.run_it("add", "--kind", "first", "--task", "a", *args, ok=False)
        self.assertFalse(self.file.exists())

    def test_damaged_file_is_kept_and_not_overwritten(self):
        self.home.mkdir()
        self.file.write_text("{oops")
        self.assertIn("damaged", self.run_it("show", ok=False))
        self.run_it("add", "--kind", "first", "--task", "a", "goal=pass", ok=False)
        self.assertEqual(self.file.read_text(), "{oops")

    def test_reset_needs_yes_and_keeps_a_backup(self):
        self.run_it("add", "--kind", "first", "--task", "a", "goal=pass")
        self.run_it("reset", ok=False)
        self.assertTrue(self.file.exists())
        self.run_it("reset", "--yes")
        self.assertFalse(self.file.exists())
        self.assertEqual(len(list(self.home.glob("progress-*.bak.json"))), 1)


if __name__ == "__main__":
    unittest.main()
