#!/usr/bin/env python3
"""test_journal_view.py — regression tests for the operator-journal publisher.

Why: the publisher is the one step where a PRIVATE input becomes a PUBLIC
artifact. Three failure modes matter and none of them announces itself:

  - the redaction silently stops working, and the journal owner's free-text notes
    ship to a public repo. A blank comment column and a missing comment column
    look the same in a diff until you count the rows;
  - the manifest's counts drift from the bytes it describes, so the provenance
    record stops being evidence and becomes decoration;
  - the published view stops being the CONTRACT it claims to be - a column
    silently vanishes, or a parameter that no verdict reads quietly comes
    back, and the schema the readers see is not the schema the builder
    promised.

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

# The full contract, as the builder defines it. The synthetic input carries
# every one of these columns, because a missing contract column is a HARD
# ERROR in the builder and the tests have to exercise that path for real.
CONTRACT = [c for c, _, _ in B.contract()]
CONTRACT_WITH_INPUTS = [c for c, _, _ in B.contract(with_verdict_inputs=True)]

# The owner's own words, as the builder knows them.
PRIVATE = list(B.REDACT_COLUMNS)

# A handful of values that must never reach a published artifact: the
# owner's own PROSE.
NEEDLES = ("a private note about this setup", "another private note",
           "a scratch note", "a catalyst note", "a theme note")

# The raw setup label and the co-trader's name. The owner decided on
# 2026-12-01 that these are NOT sensitive, so they must be PUBLISHED - a
# needle list that forbade them would assert the opposite policy.
PUBLISHED_LABELS = ("true EP", "earnings EP", "zH")

BASE = {
    "ticker": "AAA", "exchange": "NYSE", "archetype": "EP_CLASSIC",
    "archetype_source": "Bonde EP / Kullamaggi EP", "setup_raw": "true EP",
    "rating": "9", "comment": "a private note about this setup",
    "co_traders": "Bonde", "notes_raw": "a scratch note",
    "catalyst_text": "a catalyst note", "theme": "a theme note",
    "outcome_note": "", "screen_branches": "A_stockbee_4pct",
    "resolution_status": "enriched",
}

ROWS = [
    dict(BASE),
    dict(BASE, ticker="BBB", setup_raw="earnings EP", rating="",
         comment="", co_traders="", notes_raw="", catalyst_text="", theme="",
         screen_branches=""),
    dict(BASE, ticker="CCC", exchange="TSE", archetype="BREAKOUT_BASE",
         archetype_source="Bonde momentum burst / Kullamaggi breakout",
         setup_raw="breakout", rating="7", comment="another private note",
         co_traders="zH", notes_raw="a scratch note",
         catalyst_text="a catalyst note", theme="a theme note",
         screen_branches="L_stockbee_dep"),
    dict(BASE, ticker="DDD", exchange="TSE", archetype="",
         archetype_source="", setup_raw="", rating="", comment="", co_traders="",
         notes_raw="", catalyst_text="", theme="", screen_branches="",
         resolution_status="no_date"),
]

SCHEMA = [
    {"column": "ticker", "status": "provided", "type": "text", "note": "the symbol"},
    {"column": "comment", "status": "NEEDS_OPERATOR", "type": "text",
     "note": "the journal owner's own words - redacted before publication"},
]


def write_input(path, columns=None, rows=None):
    cols = columns if columns is not None else CONTRACT
    rs = rows if rows is not None else ROWS
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rs:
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

    def read_view(self):
        with open(os.path.join(self.out, "setups-journal.csv"), newline="",
                  encoding="utf-8") as f:
            r = csv.DictReader(f)
            return list(r.fieldnames), list(r)

    # ------------------------------------------------------- the contract
    def test_the_published_header_is_the_contract_in_order(self):
        """The published view's shape is a CONTRACT, not a copy of the input.

        Every column of the contract is published, in the contract's order,
        and nothing else is.
        """
        fieldnames, _ = self.read_view()
        self.assertEqual(fieldnames, CONTRACT)

    def test_a_dropped_column_is_named_in_the_manifest(self):
        """A gap is a statement about an artifact: the columns that did NOT
        ship are named, with a count, so a reader is never left guessing."""
        m = json.load(open(os.path.join(self.out, "_manifest.json"), encoding="utf-8"))
        self.assertIn("columns_dropped", m)
        self.assertEqual(m["columns_dropped"]["count"], 0)
        self.assertEqual(m["columns_dropped"]["columns"], [])
        self.assertEqual(m["publish_contract"]["count"], len(CONTRACT))
        self.assertEqual(m["publish_contract"]["published_columns"], CONTRACT)
        for group in ("owner", "verdict", "provenance"):
            self.assertIn(group, m["publish_contract"]["groups"])

    def test_the_branch_set_is_recorded_verbatim(self):
        """A verdict is only meaningful against a known set of branch
        definitions. The published artifact must say which set produced it -
        and the builder must not invent a claim about what ships."""
        m = json.load(open(os.path.join(self.out, "_manifest.json"), encoding="utf-8"))
        self.assertNotIn("branch_set", m,
                         "a build with no branch set recorded one anyway")
        # with the file, it is recorded exactly as given
        bfile = os.path.join(self.tmp, "branches.json")
        with open(bfile, "w", encoding="utf-8") as f:
            json.dump({"branches": ["A_stockbee_4pct", "V_peoplewish_shoryuken"],
                       "not_on_main": ["V_peoplewish_shoryuken"],
                       "impact_if_not_landed": {"rows_matching_only_the_unlanded_branch": 14}},
                      f)
        out = os.path.join(self.tmp, "out-branches")
        rc = B.main(["--input", self.src, "--schema", self.schema,
                     "--out", out, "--branches-file", bfile])
        self.assertEqual(rc, 0)
        m2 = json.load(open(os.path.join(out, "_manifest.json"), encoding="utf-8"))
        self.assertEqual(m2["branch_set"]["branches"],
                         ["A_stockbee_4pct", "V_peoplewish_shoryuken"])
        self.assertEqual(m2["branch_set"]["not_on_main"],
                         ["V_peoplewish_shoryuken"])
        self.assertEqual(
            m2["branch_set"]["impact_if_not_landed"]
               ["rows_matching_only_the_unlanded_branch"], 14)

    def test_a_missing_branches_file_fails_the_build(self):
        rc = B.main(["--input", self.src, "--schema", self.schema,
                     "--out", os.path.join(self.tmp, "out-nobranches"),
                     "--branches-file", os.path.join(self.tmp, "nope.json")])
        self.assertEqual(rc, 2)

    def test_a_missing_contract_column_fails_the_build(self):
        """A published field that silently vanishes is worse than a build
        that refuses to run."""
        cols = [c for c in CONTRACT if c != "rating"]
        src = os.path.join(self.tmp, "missing.csv")
        write_input(src, columns=cols)
        out = os.path.join(self.tmp, "out-missing")
        rc = B.main(["--input", src, "--schema", self.schema, "--out", out])
        self.assertEqual(rc, 3, "a missing contract column did not stop the build")
        self.assertFalse(os.path.exists(os.path.join(out, "setups-journal.csv")),
                         "a failed build still published a view")

    def test_the_audit_trail_is_published_only_on_request(self):
        """The features a verdict READS are internal by default. The flag
        publishes them - and the manifest says which mode it ran in."""
        fieldnames, _ = self.read_view()
        for c in ("close_20d_ago", "entry_close", "sma50"):
            self.assertNotIn(c, fieldnames,
                             "%s is in the default published view" % c)
        # the audit mode needs an input that carries the audit columns too
        src = os.path.join(self.tmp, "audit.csv")
        write_input(src, columns=CONTRACT_WITH_INPUTS)
        out = os.path.join(self.tmp, "out-audit")
        rc = B.main(["--input", src, "--schema", self.schema,
                     "--out", out, "--with-verdict-inputs"])
        self.assertEqual(rc, 0)
        with open(os.path.join(out, "setups-journal.csv"), newline="",
                  encoding="utf-8") as f:
            got = list(csv.DictReader(f).fieldnames)
        self.assertEqual(got, CONTRACT_WITH_INPUTS)
        m = json.load(open(os.path.join(out, "_manifest.json"), encoding="utf-8"))
        self.assertIn("input", m["publish_contract"]["groups"])
        self.assertEqual(m["columns_dropped"]["count"], 0)

    # ---------------------------------------------------------- redaction
    def test_the_owners_own_words_are_emptied_but_kept(self):
        """Every redacted column must SURVIVE the redaction - dropping one
        would move every column after it and break the published schema."""
        fieldnames, rows = self.read_view()
        self.assertEqual(len(rows), len(ROWS))
        for c in PRIVATE:
            self.assertIn(c, fieldnames,
                          "the %s column was DROPPED instead of emptied" % c)
        for row in rows:
            for c in PRIVATE:
                self.assertEqual(row[c], "",
                                 "a %s survived the redaction: %r" % (c, row[c]))

    def test_every_other_column_is_published_untouched(self):
        _, rows = self.read_view()
        for got, want in zip(rows, ROWS):
            for c in CONTRACT:
                if c in B.REDACT_COLUMNS:
                    continue
                self.assertEqual(got[c], want.get(c, ""),
                                 "column %s was altered" % c)

    def test_the_redaction_is_counted_not_silent(self):
        """Two rows of four carried at least one owner PROSE word. The
        manifest must say so, per column. The third row carried only the
        raw setup label and the co-trader's name, and those are published."""
        with open(os.path.join(self.out, "_manifest.json"), encoding="utf-8") as fh:
            m = json.load(fh)
        self.assertEqual(m["redaction"]["columns_emptied"], PRIVATE)
        self.assertEqual(m["redaction"]["rows_affected"], 2)
        # and the count for each column separately
        for c in PRIVATE:
            want = sum(1 for r in ROWS if (r.get(c) or "").strip())
            self.assertEqual(m["redaction"]["per_column"][c], want,
                             "the count for %s is wrong" % c)

    def test_manifest_counts_match_the_bytes_it_describes(self):
        with open(os.path.join(self.out, "_manifest.json"), encoding="utf-8") as fh:
            m = json.load(fh)
        fieldnames, rows = self.read_view()
        self.assertEqual(m["rows"], len(rows))
        self.assertEqual(m["columns"], len(fieldnames))
        self.assertEqual(m["coverage"]["comment"]["filled"], 0)
        self.assertEqual(m["coverage"]["ticker"]["filled"], len(rows))
        # the coverage map covers the PUBLISHED columns, not the input's
        self.assertEqual(sorted(m["coverage"].keys()), sorted(fieldnames))
        for name, rel in (("view", "setups-journal.csv"),
                          ("archetypes", "setup-archetypes.csv"),
                          ("schema", "schema.csv")):
            self.assertIn(name + "_sha256", m["files"])
            self.assertEqual(m["files"][name], rel)

    # ------------------------------------------------------- archetypes
    def test_archetype_table_counts_without_the_spelling_list(self):
        """The counts are aggregates and they stay. The spelling list is the
        owner's private shorthand and it is not published."""
        with open(os.path.join(self.out, "setup-archetypes.csv"), newline="",
                  encoding="utf-8") as f:
            r = csv.DictReader(f)
            fieldnames = list(r.fieldnames)
            rows = list(r)
        self.assertNotIn("labels", fieldnames,
                         "the spelling list is published again")
        by = {r["archetype"]: r for r in rows}
        self.assertEqual(by["EP_CLASSIC"]["rows"], "2")
        # two distinct spellings collapsed into EP_CLASSIC, counted on the
        # INPUT - counting after the redaction would report zero
        self.assertEqual(by["EP_CLASSIC"]["distinct_labels"], "2")
        self.assertEqual(by["BREAKOUT_BASE"]["rows"], "1")
        self.assertEqual(by["BREAKOUT_BASE"]["source_family"],
                         "Bonde momentum burst / Kullamaggi breakout")
        # a blank archetype is not a group
        self.assertNotIn("", by)

    def test_no_owner_word_survives_anywhere_in_the_family(self):
        """The whole family, not just the view: the archetype table must not
        carry the spellings either, and the schema contract must not name a
        third party or quote the owner's notes."""
        for name in ("setups-journal.csv", "setup-archetypes.csv", "schema.csv"):
            with open(os.path.join(self.out, name), encoding="utf-8") as f:
                body = f.read()
            for n in NEEDLES:
                self.assertNotIn(n, body,
                                 "%s still carries the owner's words: %r"
                                 % (name, n))

    def test_the_label_columns_are_published_not_emptied(self):
        """The owner's decision of 2026-12-01: the raw setup label and the
        co-trader's name are not sensitive, so they are PUBLISHED.

        A test that cannot fail is a claim, so this one asserts the values
        are actually IN the published bytes - and that the archetype table
        still carries no spelling list of its own.
        """
        for c in ("setup_raw", "co_traders"):
            self.assertNotIn(c, B.REDACT_COLUMNS,
                             "%s is redacted: the owner decided on 2026-12-01 "
                             "that it is not sensitive" % c)
        with open(os.path.join(self.out, "setups-journal.csv"),
                  encoding="utf-8") as f:
            body = f.read()
        for n in PUBLISHED_LABELS:
            self.assertIn(n, body,
                          "the published view does not carry %r, so the "
                          "decision to publish it is not in force" % n)
        with open(os.path.join(self.out, "setup-archetypes.csv"),
                  encoding="utf-8") as f:
            archetypes = f.read()
        for n in PUBLISHED_LABELS:
            self.assertNotIn(n, archetypes,
                             "the archetype table carries the spelling %r" % n)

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
        owned = os.path.join(self.out, "setups-journal.csv")
        with open(owned, "w", encoding="utf-8") as f:
            f.write("stale, from an earlier build")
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
        the owner's free-text notes verbatim, and these tests would still
        pass - so this test fails loudly when that happens.
        """
        self.assertTrue(B.REDACT_COLUMNS,
                        "REDACT_COLUMNS is empty: the publisher would publish the "
                        "owner's free-text notes verbatim")
        for c in ("comment", "notes_raw", "outcome_note", "catalyst_text",
                  "theme"):
            self.assertIn(c, B.REDACT_COLUMNS,
                          "%s is not redacted: it carries the owner's own words"
                          % c)
        # and the two the owner cleared on 2026-12-01 must stay published
        for c in ("setup_raw", "co_traders"):
            self.assertNotIn(c, B.REDACT_COLUMNS,
                             "%s is redacted again: the owner decided on "
                             "2026-12-01 that it is not sensitive" % c)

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
            self.assertEqual(m["redaction"]["per_column"], {})
        finally:
            B.REDACT_COLUMNS = original

    def test_mutation_the_contract_is_load_bearing(self):
        """The contract is load-bearing too: if it were emptied, the build
        would publish the WHOLE enriched parameter set again - the exact
        regression this contract exists to prevent - and the contract checks
        would notice."""
        original = B.contract
        try:
            B.contract = lambda with_verdict_inputs=False: []
            broken = os.path.join(self.tmp, "no-contract")
            rc = B.main(["--input", self.src, "--schema", self.schema,
                         "--out", broken])
            self.assertEqual(rc, 0)
            with open(os.path.join(broken, "setups-journal.csv"), newline="",
                      encoding="utf-8") as f:
                got = list(csv.DictReader(f).fieldnames or [])
            self.assertNotEqual(got, CONTRACT,
                                "the mutation published the contract unchanged, "
                                "so this test cannot detect it")
            self.assertEqual(len(got), 0,
                             "with no contract the build published everything")
        finally:
            B.contract = original


if __name__ == "__main__":
    unittest.main(verbosity=2)
