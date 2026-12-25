import unittest

from release import TITLE, notes, plan


class ReleaseTests(unittest.TestCase):
    def test_bumps(self):
        cases = [
            (["Better bootstrap instructions", "ci: automate releases", "docs: help"], None),
            (["fix(cli): improve error"], "v0.2.4"),
            (["perf: speed up discovery", "revert: restore defaults"], "v0.2.4"),
            (["fix: repair", "feat(skill): support review", "fix: clarify"], "v0.3.0"),
            (["chore(api)!: drop old format", "feat: improve"], "v1.0.0"),
            (["refactor: change\n\nBREAKING CHANGE: upgrade first"], "v1.0.0"),
            (["fix: change\n\nBREAKING-CHANGE: migrate"], "v1.0.0"),
            ([], None),
        ]
        for commits, expected in cases:
            with self.subTest(commits=commits):
                self.assertEqual(plan("v0.2.3", commits)[0], expected)

    def test_release_notes(self):
        tag, changes = plan("v0.2.0", ["feat: scope work (#2)\n\n- Allow checkpoints."])
        text = notes("owner/repo", "v0.2.0", tag, changes)
        for fragment in ("scope work (#2)", "Allow checkpoints.", "owner/repo@v0.3.0",
                         "spec-as-source-development@v0.3.0", "/blob/v0.3.0/README.md",
                         "/blob/main/README.md#1-install-the-latest-release", "MIT"):
            self.assertIn(fragment, text)

    def test_invalid_inputs(self):
        for title in ("new feature", "feat:", "fix:  ", "bad: title"):
            self.assertIsNone(TITLE.fullmatch(title))
        with self.assertRaises(ValueError):
            plan("v1.0.0-beta", ["fix: typo"])
