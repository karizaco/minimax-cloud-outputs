#!/usr/bin/env python3
"""test_check_artifacts.py — regression tests for the artifact checker's link rule.

Why: the link check reported SIX findings that were not rot. The two
`preopen-feed/2026-11-26-*.SKIPPED.md` markers cite the tape and digest they
deliberately did NOT write - "is intentionally absent" - and the checker called
that a broken pointer. A guard that cries wolf on a correct document gets
switched off, and then it misses the real rot.

So the exemption now exists, and these tests pin BOTH halves of it:

  * a declared absence in a skip marker is NOT a finding;
  * an UNdeclared absence is still a finding - in a skip marker, in a normal
    artifact, and anywhere else.

The exemption is deliberately narrow. If it ever widened to "any document may
opt a path out of the check", the second test here would fail.

Offline and dependency-free: it exercises the checker's own functions against
scratch files in a temp directory.

  python3 scripts/test_check_artifacts.py
Exit: 0 = all passed, 1 = a test failed.
"""
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_artifacts as C  # noqa: E402


class DeclaredAbsence(unittest.TestCase):
    """The exemption, and its boundary."""

    def test_a_declared_absence_in_a_skip_marker_is_not_a_finding(self):
        """The exact line from `preopen-feed/2026-11-26-0830.SKIPPED.md`."""
        line = ("- **Tape:** none. `preopen-feed/2026-11-26-0830.jsonl` is intentionally "
                "absent — a tape on a closed market is not a missing tape, it is a false one.")
        self.assertTrue(C.declares_absence(line))

    def test_the_house_none_field_also_declares_an_absence(self):
        for line in ("- **Digest:** none. `preopen-feed/x.md` is absent.",
                     "* **Tape:** none — nothing was written."):
            self.assertTrue(C.declares_absence(line), line)

    def test_an_ordinary_line_does_not_declare_an_absence(self):
        for line in ("The capture wrote `preopen-feed/2026-11-26-0830.jsonl` as usual.",
                     "See `daily-screens/2026-11-27/daily-sweep.md` for the numbers."):
            self.assertFalse(C.declares_absence(line), line)

    def test_the_exemption_is_scoped_to_skip_markers(self):
        tmp = tempfile.mkdtemp()
        try:
            marker = os.path.join(tmp, "2026-11-26-0830.SKIPPED.md")
            brief = os.path.join(tmp, "2026-11-26-brief.md")
            refs = os.path.join(tmp, "skipped-markers", "x_SKIPPED_y.md")
            os.makedirs(os.path.dirname(refs), exist_ok=True)
            for p in (marker, brief, refs):
                open(p, "w").close()
            self.assertTrue(C.is_skip_marker(marker))
            self.assertTrue(C.is_skip_marker(refs))
            self.assertFalse(C.is_skip_marker(brief))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_a_citation_that_does_not_resolve_is_still_a_finding(self):
        """The guard keeps its teeth: an UNdeclared absence is still rot."""
        tmp = tempfile.mkdtemp()
        old_repo, old_index = C.REPO, C.INDEX
        try:
            os.makedirs(os.path.join(tmp, "preopen-feed"), exist_ok=True)
            marker = os.path.join(tmp, "preopen-feed", "x.SKIPPED.md")
            with open(marker, "w") as fh:
                fh.write("# marker\n\n"
                         "- **Tape:** none. `preopen-feed/x.jsonl` is intentionally absent.\n"
                         "\n"
                         "And an undeclared one: `preopen-feed/never-written.jsonl` is also cited.\n")
            C.REPO = tmp
            C.INDEX = os.path.join(tmp, "ARTIFACT-INDEX.md")
            findings, _checked = C.check_links()
            self.assertEqual(len(findings), 1, findings)
            self.assertIn("never-written.jsonl", findings[0])
            self.assertNotIn("x.jsonl", findings[0])
        finally:
            C.REPO, C.INDEX = old_repo, old_index
            shutil.rmtree(tmp, ignore_errors=True)

    def test_the_repo_itself_has_no_unresolved_citations(self):
        """The live repo: the check that used to report six findings is clean."""
        findings, checked = C.check_links()
        self.assertEqual(findings, [], "\n".join(findings))
        self.assertGreater(checked, 0, "no citation was checked - the test is vacuous")

    def test_every_known_absence_is_still_absent(self):
        """KNOWN_ABSENT is an exemption for artifacts that were NEVER produced. If one
        of them appears (a late backfill), its entry is stale and must be removed -
        otherwise the list would quietly grow into a blanket exemption."""
        present = [p for p in C.KNOWN_ABSENT if os.path.exists(os.path.join(C.REPO, p))]
        self.assertEqual(present, [], "these 'never produced' paths now exist: %s" % present)

    def test_every_known_absence_says_why(self):
        for path, why in C.KNOWN_ABSENT.items():
            self.assertGreater(len(why.split()), 5, "%s has no real reason" % path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
