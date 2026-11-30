#!/usr/bin/env python3
"""test_journal_view.py — regression tests for the operator-journal publisher.

Why: the publisher is the one step where a PRIVATE input becomes a PUBLIC
artifact. Two failure modes matter and neither announces itself:

  - the redaction silently stops working, and the operator's free-text notes
    ship to a public repo. A blank comment column and a missing comment column
    look the same in a diff until you count the rows;
  - the manifest's counts drift from the bytes it describes, so the provenance
    record stops being evidence and becomes decoration.

The publisher is run against a SYNTHETIC mini-input in a temp directory, so a
test never depends on the real journal and never modifies it.

Offline and dependency-free: the Cloud sandbox has no PyPI access.

  python3 scripts/test_journal_view.py
Exit: 0 = all passed, 1 = a test failed.
"""
import csv
import importlib
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_journal_view as B  # noqa: E402

FIELDS = ["ticker", "exchange", "archetype", "archetype_source", "setup_raw",
          "rating", "comment", "screen_branches", "resolution_status"]

ROWS = [
    {"ticker": "AAA", "exchange": "NYSE", "archetype": "EP_CLASSIC",
     "archetype_source": "Bonde EP / Kullamaggi EP", "setup_raw": "true EP",
     "rating": "9", "comment": "a private note about this setup",
     "screen_branches": "A_stockbee_4pct", "resolution_status": "enriched"},
    {"ticker": "BBB", "exchange": "NYSE", "archetype": "EP_CLASSIC",
     "archetype_source": "Bonde EP / Kullamaggi EP", "setup_raw": "earnings EP",
     "rating": "", "comment": "", "screen_branches": "", "resolution_status": "enriched"},
    {"ticker": "CCC", "exchange": "TSE", "archetype": "BREAKOUT_BASE",
     "archetype_source": "Bonde momentum burst / Kullamaggi breakout",
     "setup_raw": "breakout", "rating": "7", "comment": "another private note",
     "screen_branches": "L_stockbee_dep", "resolution_status": "enriched"},
    {"ticker": "DDD", "exchange": "TSE", "archetype": "",
     "archetype_source": "", "setup_raw": "", "rating": "", "comment": "",
     "screen_branches": "", "resolution_status": "no_date"},
]

SCHEMA = [
    {"column": "ticker", "status": "provided", "type": "text", "note": "the symbol"},
    {"column": "comment", "status": "NEEDS_OPERATOR", "type": "text",
     "note": "the operator's own words - redacted before publication"},
]


def write_input(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)


def write_schema(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["column", "status", "type", "note"])
        w.writeheader()
        for r in SCHEMA:
            w.writerow(r)


class JournalViewTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="journal-view-test-")
        self.src = os.path.join(self.tmp, "in.csv")
        self.schema = os.path.join(self.tmp, "schema.csv")
        self.out = os.path.join(self.tmp, "out")
        write_input(self.src)
        write_schema(self.schema)
        rc = B.main(["--input", self.src, "--schema", self.schema, "--out", self.out])
        self.assertEqual(rc, 0)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # ---------------------------------------------------------- redaction
    def test_comment_column_is_emptied_but_kept(self):
        """The column must SURVIVE the redaction - dropping it would move every
        column after it and break the published schema."""
        with open(os.path.join(self.out, "setups-journal.csv"), newline="",
                  encoding="utf-8") as f:
            r = csv.DictReader(f)
            self.assertIn("comment", r.fieldnames)
            rows = list(r)
        self.assertEqual(len(rows), len(ROWS))
        for row in rows:
            self.assertEqual(row["comment"], "",
                             "a comment survived the redaction: %r" % row["comment"])

    def test_every_other_column_is_published_untouched(self):
        with open(os.path.join(self.out, "setups-journal.csv"), newline="",
                  encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        for got, want in zip(rows, ROWS):
            for c in FIELDS:
                if c == "comment":
                    continue
                self.assertEqual(got[c], want[c], "column %s was altered" % c)

    def test_the_redaction_is_counted_not_silent(self):
        """Two rows of four carried a comment. The manifest must say so."""
        with open(os.path.join(self.out, "_manifest.json"), encoding="utf-8") as fh:
            m = json.load(fh)
        self.assertEqual(m["redaction"]["columns_emptied"], ["comment"])
        self.assertEqual(m["redaction"]["rows_affected"], 2)

    def test_manifest_counts_match_the_bytes_it_describes(self):
        with open(os.path.join(self.out, "_manifest.json"), encoding="utf-8") as fh:
            m = json.load(fh)
        with open(os.path.join(self.out, "setups-journal.csv"), newline="",
                  encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(m["rows"], len(rows))
        self.assertEqual(m["columns"], len(rows[0]))
        self.assertEqual(m["coverage"]["comment"]["filled"], 0)
        self.assertEqual(m["coverage"]["ticker"]["filled"], len(rows))
        for name, rel in (("view", "setups-journal.csv"),
                          ("archetypes", "setup-archetypes.csv"),
                          ("schema", "schema.csv")):
            self.assertIn(name + "_sha256", m["files"])
            self.assertEqual(m["files"][name], rel)

    # ------------------------------------------------------- archetypes
    def test_archetype_table_counts_and_labels(self):
        with open(os.path.join(self.out, "setup-archetypes.csv"), newline="",
                  encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        by = {r["archetype"]: r for r in rows}
        self.assertEqual(by["EP_CLASSIC"]["rows"], "2")
        self.assertEqual(by["EP_CLASSIC"]["distinct_labels"], "2")
        self.assertIn("true EP", by["EP_CLASSIC"]["labels"])
        self.assertIn("earnings EP", by["EP_CLASSIC"]["labels"])
        self.assertEqual(by["BREAKOUT_BASE"]["rows"], "1")
        self.assertEqual(by["BREAKOUT_BASE"]["source_family"],
                         "Bonde momentum burst / Kullamaggi breakout")
        # a blank archetype is not a group
        self.assertNotIn("", by)

    def test_archetype_rows_sum_to_the_labelled_rows(self):
        with open(os.path.join(self.out, "setup-archetypes.csv"), newline="",
                  encoding="utf-8") as f:
            total = sum(int(r["rows"]) for r in csv.DictReader(f))
        self.assertEqual(total, sum(1 for r in ROWS if r["archetype"]))

    def test_manifest_names_the_files_it_does_not_write(self):
        """The inventory must be complete even for the files this builder does
        not generate: the narrative and the client-safe twin."""
        m = json.load(open(os.path.join(self.out, "_manifest.json"), encoding="utf-8"))
        self.assertEqual(m["files"]["narrative"], "setups-journal.md")
        self.assertEqual(m["files"]["client_safe_twin"],
                         "derived/client-safe/operator-journal/setups-journal.md")
        self.assertIsNone(m["files"]["narrative_sha256"],
                          "no narrative existed, so it must not claim a hash")

    # ------------------------------------------------------ determinism
    def test_the_build_is_deterministic(self):
        before = {}
        for n in ("setups-journal.csv", "setup-archetypes.csv", "schema.csv",
                  "_manifest.json"):
            with open(os.path.join(self.out, n), "rb") as f:
                before[n] = f.read()
        out2 = os.path.join(self.tmp, "out2")
        B.main(["--input", self.src, "--schema", self.schema, "--out", out2])
        for n, blob in before.items():
            with open(os.path.join(out2, n), "rb") as f:
                self.assertEqual(blob, f.read(), "%s is not byte-identical" % n)

    def test_a_second_build_replaces_the_files_it_owns(self):
        """A rebuild must replace what it generates, and must NOT delete what it
        does not own: the narrative brief is authored in place, and the
        client-safe twin is rendered by another tool. Wiping the directory
        would delete an author's work."""
        # a stale copy of an OWNED output
        owned = os.path.join(self.out, "setups-journal.csv")
        with open(owned, "w", encoding="utf-8") as f:
            f.write("stale, from an earlier build")
        # a file the builder does NOT own
        authored = os.path.join(self.out, "setups-journal.md")
        with open(authored, "w", encoding="utf-8") as f:
            f.write("# the authored brief")
        B.main(["--input", self.src, "--schema", self.schema, "--out", self.out])
        with open(owned, encoding="utf-8") as f:
            body = f.read()
        self.assertNotIn("stale", body, "a rebuild left the previous output in place")
        self.assertTrue(os.path.exists(authored),
                        "the rebuild deleted the authored brief, which it does "
                        "not own")

    # -------------------------------------- the test can actually fail
    def test_mutation_the_redaction_is_load_bearing(self):
        """House rule: a test that cannot fail is a failure.

        Break the redaction on purpose and prove the redaction checks catch
        it. If REDACT_COLUMNS were emptied, the published artifact would carry
        the operator's notes and these tests would still pass - so this test
        fails loudly when that happens.
        """
        self.assertTrue(B.REDACT_COLUMNS,
                        "REDACT_COLUMNS is empty: the publisher would publish the "
                        "operator's free-text notes verbatim")
        self.assertIn("comment", B.REDACT_COLUMNS)

        original = B.REDACT_COLUMNS
        try:
            B.REDACT_COLUMNS = ()
            broken = os.path.join(self.tmp, "broken")
            B.main(["--input", self.src, "--schema", self.schema, "--out", broken])
            with open(os.path.join(broken, "setups-journal.csv"), newline="",
                      encoding="utf-8") as f:
                leaked = [r["comment"] for r in csv.DictReader(f) if r["comment"]]
            self.assertTrue(leaked,
                            "the mutation did not leak anything, so this test "
                            "cannot detect a broken redaction")
            # and the count would have said so, which is the point
            with open(os.path.join(broken, "_manifest.json"), encoding="utf-8") as fh:
                m = json.load(fh)
            self.assertEqual(m["redaction"]["rows_affected"], 0)
        finally:
            B.REDACT_COLUMNS = original


if __name__ == "__main__":
    unittest.main(verbosity=2)
