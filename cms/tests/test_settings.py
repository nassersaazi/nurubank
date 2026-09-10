import subprocess

from django.test import SimpleTestCase

from nurubank.settings.dev import _git_branch


class GitBranchTests(SimpleTestCase):
    """The dev database file is named for the branch, so switching branches
    does not clobber the other branch's content."""

    def test_matches_what_git_reports(self):
        expected = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip().replace("/", "-")
        self.assertEqual(_git_branch(), expected)

    def test_never_returns_a_path_separator(self):
        self.assertNotIn("/", _git_branch())
