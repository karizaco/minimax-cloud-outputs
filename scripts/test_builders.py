#!/usr/bin/env python3
"""test_builders.py — regression tests for the derived-view builders.

Why: each builder joins cron artifacts into a view. A builder that reads the
wrong column, or groups two rows that should be one, produces a plausible
artifact with a wrong number in it, and nothing in the repo says so. Three
such failures have shipped:

  - the setup journal grouped the stylist combination by its RAW SPELLING, so
    `peoplewish|qullamaggie` and `qullamaggie|peoplewish` were two groups with
    medians of -7.57 and +2.34. The same people, opposite conclusions, from
    spelling alone;
  - the gap reconciliation picked the session to join against from the
    reactions file's `Ref asof` column, which is the base of the `Chg %` column
    and NOT of the pre-market column. That dated the join two sessions early
    and turned held gaps into false reversals - 141 of 198 "reversed";
  - the run ledger called a routine's first days a "miss", when the fleet was
    still starting up.

Every builder is run against a SYNTHETIC mini-repo in a temp directory, so a
test does not depend on the live archive's shape and never modifies it.

Offline and dependency-free: the Cloud sandbox has no PyPI access.

  python3 scripts/test_builders.py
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
import _joinlib as J  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------------------------------------------------------------- fixtures

TIER_A_HEADER = ("symbol,stylists,n_stylists,origins,screen_close_resolved,"
                 "chg_pct_resolved,today_close,today_change,today_volume,"
                 "sector,data_date,source\n")

EOD_HEADER = ("date,ticker,name,open,high,low,close,volume,change_pct,"
              "market_cap,sector,currency,exchange,rel_volume,gap_pct,"
              "avg_daily_dollar_volume,data_quality\n")


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(header)
        for row in rows:
            fh.write(row)


def mini_repo(root):
    """A small but realistic tree: two screen sessions, an EOD file, a brief.

    The two sessions are CONSECUTIVE BOARD DATES with a weekend between them,
    which is what makes the streak rule testable.
    """
    screens = os.path.join(root, "daily-screens")

    # Session 1 (Thursday) and session 2 (Monday). Three calendar days apart,
    # one session apart.
    write_csv(
        os.path.join(screens, "2026-11-05", "tier-a.csv"),
        TIER_A_HEADER,
        [
            "ACME,peoplewish|qullamaggie,2,A|B,10.00,5.0,10.50,5.00,1000,"
            "Technology Services,2026-11-04,mcp+tv\n",
            "BETA,jeff_sun|stockbee,2,C|D,20.00,1.0,20.10,0.50,2000,"
            "Electronic Technology,2026-11-04,mcp+tv\n",
        ])
    write_csv(
        os.path.join(screens, "2026-11-05", "focus.csv"),
        TIER_A_HEADER,
        [
            "ACME,peoplewish|qullamaggie,2,A|B,10.00,5.0,10.50,5.00,1000,"
            "Technology Services,2026-11-04,mcp+tv\n",
            "BETA,jeff_sun|stockbee,2,C|D,20.00,1.0,20.10,0.50,2000,"
            "Electronic Technology,2026-11-04,mcp+tv\n",
            "GAMMA,stockbee,1,E,30.00,2.0,30.10,0.33,3000,"
            "Health Technology,2026-11-04,mcp+tv\n",
        ])

    write_csv(
        os.path.join(screens, "2026-11-06", "tier-a.csv"),
        TIER_A_HEADER,
        [
            # The SAME combination as session 1, spelled in the other order.
            "ACME,qullamaggie|peoplewish,2,B|A,10.50,1.0,11.20,6.67,1500,"
            "Technology Services,2026-11-05,mcp+tv\n",
            # A name that was on session 1 and is gone.
            "OMEGA,stockbee,1,E,40.00,1.0,40.10,0.25,500,"
            "Health Technology,2026-11-05,mcp+tv\n",
        ])
    write_csv(
        os.path.join(screens, "2026-11-06", "focus.csv"),
        TIER_A_HEADER,
        [
            "ACME,qullamaggie|peoplewish,2,B|A,10.50,1.0,11.20,6.67,1500,"
            "Technology Services,2026-11-05,mcp+tv\n",
            "OMEGA,stockbee,1,E,40.00,1.0,40.10,0.25,500,"
            "Health Technology,2026-11-05,mcp+tv\n",
        ])

    # The Stalk board - the skill's SETUP tier, which the tier-a list is not.
    write_csv(
        os.path.join(screens, "2026-11-05", "stalk.csv"),
        TIER_A_HEADER,
        [
            "ACME,peoplewish|qullamaggie,2,A|B,10.00,5.0,10.50,5.00,1000,"
            "Technology Services,2026-11-04,mcp+tv\n",
        ])
    write_csv(
        os.path.join(screens, "2026-11-06", "stalk.csv"),
        TIER_A_HEADER,
        [
            "ACME,qullamaggie|peoplewish,2,B|A,10.50,1.0,11.20,6.67,1500,"
            "Technology Services,2026-11-05,mcp+tv\n",
        ])

    # The settled session after the second screen - the journal's entry session.
    write_csv(
        os.path.join(root, "us-eod", "2026-11-06.csv"),
        EOD_HEADER,
        [
            "2026-11-06,ACME,Acme Corp,10.60,11.40,10.50,11.20,1500,6.667,"
            "1000000,Technology Services,USD,NASDAQ,1.5,1.0,5000000,OK\n",
            "2026-11-06,BETA,Beta Inc,20.20,20.30,19.00,19.20,2000,-4.50,"
            "1000000,Electronic Technology,USD,NASDAQ,1.0,-1.0,5000000,OK\n",
        ])

    # The PRIOR session. The morning file's `Close` column must match this
    # file's closes for the join to be verifiable - that is how the session is
    # resolved, and `Ref asof` is NOT consulted.
    write_csv(
        os.path.join(root, "us-eod", "2026-11-05.csv"),
        EOD_HEADER,
        [
            "2026-11-05,ACME,Acme Corp,10.00,10.60,9.90,10.50,1000,5.00,"
            "1000000,Technology Services,USD,NASDAQ,1.0,0.5,5000000,OK\n",
            "2026-11-05,BETA,Beta Inc,20.00,20.20,19.90,20.10,2000,0.50,"
            "1000000,Electronic Technology,USD,NASDAQ,1.0,-0.5,5000000,OK\n",
        ])

    # A reactions file whose `Close` column matches the 2026-11-05 closes and
    # whose `Ref asof` names an EARLIER session - the two-session-early trap.
    reactions = os.path.join(root, "earnings", "2026-11-06-reactions.md")
    os.makedirs(os.path.dirname(reactions), exist_ok=True)
    with open(reactions, "w", encoding="utf-8") as fh:
        fh.write(
            "# Earnings reaction scanner - 2026-11-06\n\n"
            "## US - Headline table\n\n"
            "| Ticker | Venue | Close | Chg % | Pre-mkt % | Ref close | Ref asof | Tag | "
            "Last earnings | Catalyst |\n"
            "|---|---|---|---|---|---|---|---|---|---|\n"
            "| ACME | NASDAQ | 10.50 | 5.00 | 8.00 | 9.50 | 2026-11-04 | PRE_GAP | "
            "2026-11-01 (5d ago) | Q3 beat, guidance raised |\n"
            "| BETA | NYSE | 20.10 | 0.50 | 3.00 | 19.50 | 2026-11-04 | PRE_GAP | "
            "2026-11-01 (5d ago) | no catalyst lookup (outside the per-run budget) |\n"
            "| ZETA | NYSE | 5.00 | 1.00 | 9.00 | 4.60 | 2026-11-04 | PRE_GAP | "
            "2026-11-01 (5d ago) | no catalyst lookup (outside the per-run budget) |\n")
    return root


def run_builder(module_name, root, extra_argv=()):
    """Run a builder with the shared reader's REPO pointed at the temp tree.

    The builders do not keep their own REPO. They read `J.REPO` at call time,
    and every builder imports the same `_joinlib` module, so patching that one
    object redirects all of them.
    """
    mod = importlib.import_module(module_name)
    original = J.REPO
    J.REPO = root
    try:
        return mod.main([module_name] + list(extra_argv))
    finally:
        J.REPO = original


class BuilderCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="builders-test-")
        self.root = mini_repo(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class Persistence(BuilderCase):
    def test_streak_counts_board_dates_not_calendar_days(self):
        """ACME is on two boards three CALENDAR days apart.

        A streak must survive the weekend: the gap is one session, not three
        days. The rule is consecutive BOARD DATES.
        """
        run_builder("build_persistence", self.root)
        path = os.path.join(self.root, "derived", "persistence.json")
        self.assertTrue(os.path.exists(path), "persistence.json was not written")
        data = json.load(open(path, encoding="utf-8"))
        acme = data["names"]["ACME"]
        self.assertEqual(acme["tier-a"]["days"], 2)
        self.assertEqual(acme["tier-a"]["streak_current"], 2,
                         "a weekend between two boards must not break a streak")
        self.assertEqual(acme["tier-a"]["streak_longest"], 2)

    def test_departure_is_reported_with_its_exit_streak(self):
        run_builder("build_persistence", self.root)
        data = json.load(open(os.path.join(self.root, "derived", "persistence.json"),
                              encoding="utf-8"))
        # BETA was on the 11-05 board and is gone from the 11-06 board.
        gone = [d for d in data["departures"] if d["ticker"] == "BETA"]
        self.assertTrue(gone, "a name that left the board was not reported")
        self.assertEqual(gone[0]["streak_at_exit"], 1)

    def test_stylist_combination_is_order_independent(self):
        """THE bug: the journal grouped by the raw spelling.

        `peoplewish|qullamaggie` and `qullamaggie|peoplewish` are the same
        combination and must produce one group, not two.
        """
        run_builder("build_setups", self.root)
        path = os.path.join(self.root, "derived", "setup-journal.csv")
        self.assertTrue(os.path.exists(path), "setup-journal.csv was not written")
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
        combos = set()
        for r in rows:
            if r["stylists"]:
                combos.add(r["stylists"])
        self.assertIn("peoplewish|qullamaggie", combos)
        self.assertNotIn("qullamaggie|peoplewish", combos,
                         "the combination was not canonicalised")

    def test_sub_screen_label_folds_into_its_parent(self):
        """`bonde_4pct` is a stockbee sub-screen, not a sixth stylist."""
        build_setups = importlib.import_module("build_setups")
        combo, _unknown = build_setups.canonical_combination(
            ["bonde_4pct", "qullamaggie"])
        self.assertEqual(combo, ("qullamaggie", "stockbee"))

    def test_a_count_is_not_a_stylist_name(self):
        """On 2026-11-02 the `stylists` column holds the COUNT.

        Treating `3` as a name would group every name that hit three
        stylists together.
        """
        build_setups = importlib.import_module("build_setups")
        combo, _unknown = build_setups.canonical_combination(["3"])
        self.assertIsNone(combo)

    def test_unmapped_tokens_are_reported_not_guessed(self):
        build_setups = importlib.import_module("build_setups")
        combo, unknown = build_setups.canonical_combination(["zzzz"])
        self.assertIsNone(combo)
        self.assertEqual(unknown, ["zzzz"])

    def test_a_comma_separated_prose_list_keeps_every_stylist(self):
        """THE bug, found while writing these tests.

        On 2026-10-29 the combination lives in `origins` as a prose list -
        `"RS leader, ADR + velocity, CANSLIM"`. Splitting only on `;` and `|`
        left the whole string as ONE token, and the first marker it matched won,
        so a name that hit three stylists was recorded as hitting one.
        """
        build_setups = importlib.import_module("build_setups")
        row = {"origins": "RS leader, ADR + velocity, CANSLIM"}
        tokens = build_setups.stylist_tokens(row)
        self.assertEqual(len(tokens), 3,
                         "the prose list was not split: %r" % tokens)
        combo, _unknown = build_setups.canonical_combination(tokens)
        self.assertEqual(combo, ("jeff_sun", "peoplewish", "qullamaggie"))

    def test_a_single_token_may_carry_more_than_one_stylist(self):
        """Even unsplit, one token must contribute every bucket it names."""
        build_setups = importlib.import_module("build_setups")
        combo, _unknown = build_setups.canonical_combination(
            ["RS leader, ADR + velocity, CANSLIM"])
        self.assertEqual(combo, ("jeff_sun", "peoplewish", "qullamaggie"))


class GapReconciliation(BuilderCase):
    def test_session_resolved_by_close_column_not_ref_asof(self):
        """THE bug: the join was dated by `Ref asof`.

        `Ref asof` is the base of the `Chg %` column - NOT of the pre-market
        column. Using it dated the join two sessions early and turned held
        gaps into false reversals.
        """
        run_builder("build_gap_reconciliation", self.root)
        path = os.path.join(self.root, "derived", "2026-11-06", "gap-reconciliation.csv")
        self.assertTrue(os.path.exists(path), "gap-reconciliation.csv was not written")
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
        acme = next(r for r in rows if r["ticker"] == "ACME")
        # The pre-market gap was +8% and the session closed +6.67%. Same sign,
        # and 6.67 is at least half of 8 - so the gap HELD. It did not reverse.
        self.assertEqual(acme["outcome"], "held",
                         "a held gap was labelled %r" % acme["outcome"])
        self.assertEqual(acme["settled_change_pct"], "6.667")

    def test_the_session_base_is_verified_against_the_close_column(self):
        """The morning file's `Close` column matches the prior session's closes.

        That match is how the session is resolved, and it is what makes the
        labels trustworthy. A base that matches nothing must be said to be
        unverified rather than used quietly.
        """
        run_builder("build_gap_reconciliation", self.root)
        md = open(os.path.join(self.root, "derived", "2026-11-06",
                               "gap-reconciliation.md"), encoding="utf-8").read()
        self.assertIn("Session resolution is verified", md,
                      "the base was not verified:\n%s" % md[:2000])
        self.assertNotIn("unverified", md.lower(),
                         "a matching base was reported as unverified")

    def test_unverified_base_is_said_so(self):
        """A base that matches no settled session must be marked unverified."""
        # The prior session is what the morning `Close` column is matched against.
        # Replacing only the fire-date file leaves that match intact, so the
        # base stays verified. Both files have to disagree.
        for name in ("2026-11-05.csv", "2026-11-06.csv"):
            write_csv(
                os.path.join(self.root, "us-eod", name),
                EOD_HEADER,
                ["2026-11-06,ZZZ,Zed,1,1,1,1,1,0,1,Tech,USD,NASDAQ,1,0,1,OK\n"])
        run_builder("build_gap_reconciliation", self.root)
        md = open(os.path.join(self.root, "derived", "2026-11-06",
                               "gap-reconciliation.md"), encoding="utf-8").read()
        self.assertIn("unverified", md.lower())

    def test_no_settled_row_is_no_close_not_dropped(self):
        """ZETA has no settled row. It must be labelled, not silently absent."""
        run_builder("build_gap_reconciliation", self.root)
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "2026-11-06", "gap-reconciliation.csv"),
            encoding="utf-8")))
        tickers = [r["ticker"] for r in rows]
        self.assertIn("ZETA", tickers, "a name with no settled row was dropped")
        zeta = next(r for r in rows if r["ticker"] == "ZETA")
        self.assertEqual(zeta["outcome"], "no_close")


class ThesisScore(BuilderCase):
    def _brief(self, name, body):
        path = os.path.join(self.root, "daily-briefs", name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)

    def test_source_health_partial_is_not_a_thesis_verdict(self):
        """`PARTIAL` in a source-health table means the SOURCE was partial.

        Scoring it as a thesis verdict would invent partial holds.
        """
        self._brief("2026-11-06-pre-market.md",
                    "# Brief\n\n"
                    "## Source health\n\n"
                    "| Source | Status |\n|---|---|\n"
                    "| Yahoo chart API | PARTIAL |\n"
                    "| Some tool | OK |\n")
        run_builder("build_thesis_score", self.root)
        path = os.path.join(self.root, "derived", "thesis-score.csv")
        self.assertTrue(os.path.exists(path), "thesis-score.csv was not written")
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
        self.assertEqual([r for r in rows if r["verdict"] == "PARTIAL"], [],
                         "a source-health PARTIAL was scored as a thesis verdict")

    def test_thesis_verdicts_are_extracted(self):
        self._brief("2026-11-06-pre-market.md",
                    "# Brief\n\n"
                    "## Yesterday's brief - what happened\n\n"
                    "| Name | Setup (yesterday) | Yesterday's close | Today's move | "
                    "Thesis held? |\n|---|---|---|---|---|\n"
                    "| ACME | a setup | 10.50 | +6.67% | HELD (the level held) |\n"
                    "| BETA | a setup | 20.10 | -4.50% | BROKE (traded through) |\n")
        run_builder("build_thesis_score", self.root)
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "thesis-score.csv"), encoding="utf-8")))
        verdicts = {r["ticker"]: r["verdict"] for r in rows}
        self.assertEqual(verdicts.get("ACME"), "HELD")
        self.assertEqual(verdicts.get("BETA"), "BROKE")

    def test_briefs_with_no_score_are_counted_as_unscored(self):
        self._brief("2026-11-05-pre-market.md", "# Brief\n\nNo verdict table here.\n")
        run_builder("build_thesis_score", self.root)
        md = open(os.path.join(self.root, "derived", "thesis-score.md"),
                  encoding="utf-8").read()
        self.assertIn("published no thesis score", md)


class Confirmation(BuilderCase):
    def test_a_name_in_three_families_counts_three(self):
        """The whole point of the view: agreement is measurable."""
        for name, body in (
            ("ntrt/2026-11-06.md",
             "# Brief\n\n| Ticker | Gap |\n|---|---|\n| ACME | +8.0% |\n"),
            ("options-flow/2026-11-06.md",
             "# Flow\n\n| Ticker | Side |\n|---|---|\n| ACME | C |\n"),
            ("earnings/2026-11-06-reactions.md",
             "# Reactions\n\n| Ticker | Venue | Pre-mkt % | Tag |\n|---|---|---|---|\n"
             "| ACME | NASDAQ | +8.0 | PRE_GAP |\n"),
        ):
            path = os.path.join(self.root, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(body)
        run_builder("build_confirmation", self.root)
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "2026-11-06", "confirmation.csv"), encoding="utf-8")))
        acme = next((r for r in rows if r["ticker"] == "ACME"), None)
        self.assertIsNotNone(acme, "ACME was not found")
        self.assertGreaterEqual(int(acme["n_families"]), 3)


class RunLedger(BuilderCase):
    def test_a_routine_before_its_onset_is_not_a_miss(self):
        """The fleet was still starting up on the first sessions.

        A day before a routine had published anything here is not a miss.
        """
        run_builder("build_run_ledger", self.root)
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "run-ledger.csv"), encoding="utf-8")))
        states = {r["state"] for r in rows}
        self.assertIn("before_onset", states,
                      "a pre-onset day was classified as a miss")

    def test_calendar_boundaries_are_distinguished(self):
        run_builder("build_run_ledger", self.root)
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "run-ledger.csv"), encoding="utf-8")))
        for r in rows:
            self.assertIn(r["state"], (
                "published", "published_off_schedule", "published_before_calendar",
                "published_after_calendar", "missing", "before_onset"),
                "unknown state %r" % r["state"])


class RunLedgerWeekendsAndRecords(BuilderCase):
    """2026-12-27: a WEEKEND routine was matched against TRADING sessions, so every
    Saturday/Sunday delivery read "off schedule" and #01/#06/#14/#22 showed 0 published
    for the whole archive. And the run records push_artifact.sh now commits are joined."""

    def _write(self, rel, body="x\n"):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)

    def _rows(self):
        run_builder("build_run_ledger", self.root)
        return list(csv.DictReader(open(os.path.join(
            self.root, "derived", "run-ledger.csv"), encoding="utf-8")))

    def _md(self):
        return open(os.path.join(self.root, "derived", "run-ledger.md"), encoding="utf-8").read()

    def setUp(self):
        super().setUp()
        # A Monday session, so the calendar range spans the weekend of 11-07/11-08.
        self._write("us-eod/2026-11-09.csv", "ticker,close\nACME,1\n")

    def test_a_saturday_routine_is_published_on_schedule(self):
        self._write("daily-screens/2026-11-07/weekly-ipo.md", "# IPO\n")
        r = [x for x in self._rows() if x["routine"].startswith("06-")]
        self.assertEqual([x["state"] for x in r if x["date"] == "2026-11-07"], ["published"])

    def test_an_iso_week_artifact_is_its_sunday_delivery(self):
        self._write("mcp-health/2026-W45.md", "# health\n")
        r = [x for x in self._rows() if x["routine"].startswith("01-")]
        self.assertEqual([(x["date"], x["state"]) for x in r if x["artifact"]],
                         [("2026-11-08", "published")])

    def test_a_missing_sunday_is_a_miss_once_the_routine_has_started(self):
        self._write("macro-calendar/2026-11-01-week-ahead.md", "# wk\n")
        r = {x["date"]: x["state"] for x in self._rows() if x["routine"].startswith("14-")}
        self.assertEqual(r.get("2026-11-08"), "missing")

    def test_a_run_record_is_joined_to_its_artifact(self):
        self._write("us-stocks-in-play/2026-11-06-open.md", "# open\n")
        self._write("runs/2026-11/2026-11-06__17__us-stocks-in-play-open.json", json.dumps({
            "schema": "run-record/1", "nn": "17",
            "artifact": "us-stocks-in-play/2026-11-06-open.md",
            "artifact_date": "2026-11-06", "run_status": "late", "delivery_lag_min": 46,
            "status_consistent": False, "scan_state": "degraded"}))
        r = [x for x in self._rows() if x["artifact"] == "us-stocks-in-play/2026-11-06-open.md"]
        self.assertEqual(len(r), 1)
        self.assertEqual((r[0]["run_status"], r[0]["delivery_lag_min"], r[0]["status_consistent"]),
                         ("late", "46", "False"))
        md = self._md()
        self.assertIn("## Delivery timing (from the run records)", md)
        self.assertIn("| 17-us-stocks-in-play-open | 1 | 1 | 46 | 46 | 1 |", md)

    def test_no_records_is_said_not_hidden(self):
        self._rows()
        self.assertIn("No run records yet", self._md())


class ReadingLayer(BuilderCase):
    """2026-12-27: the human-facing views - _fleetview, exceptions, Today, scorecard,
    dashboard. Each test names the behaviour a reader depends on."""

    def _write(self, rel, body):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)

    def test_a_banner_that_disagrees_with_its_front_matter_is_caught(self):
        import _fleetview as F
        self._write("x.md", "---\nstatus: ok\ndegraded_sources: 2\n---\n# T\n\n"
                            "**DEGRADED 2 · ACME · two feeds blocked**\n")
        c = F.status_claims(os.path.join(self.root, "x.md"))
        self.assertEqual((c["scan"], c["scan_n"], c["consistent"]), ("degraded", 2, False))

    def test_an_agreeing_artifact_is_consistent(self):
        import _fleetview as F
        self._write("y.md", "---\nstatus: degraded\ndegraded_sources: 2\n---\n# T\n\n"
                            "**DEGRADED 2 · ACME · two feeds blocked**\n")
        self.assertTrue(F.status_claims(os.path.join(self.root, "y.md"))["consistent"])

    def test_an_ok_banner_over_degraded_sources_is_caught(self):
        """The 2026-12-23 reminders file: `**OK ...**` beside `degraded_sources: 6`."""
        import _fleetview as F
        self._write("z.md", "---\nstatus: ok\ndegraded_sources: 6\n---\n# T\n\n**OK · none · quiet**\n")
        self.assertFalse(F.status_claims(os.path.join(self.root, "z.md"))["consistent"])

    def test_a_sign_flip_is_a_conflict_and_pull_noise_is_not(self):
        import build_exceptions as BX
        views = {
            "FLIP": {"a": {"gap": -7.2, "catalyst": None, "says_none": False},
                     "b": {"gap": 12.4, "catalyst": None, "says_none": False}},
            "NOISE": {"a": {"gap": 120.0, "catalyst": None, "says_none": False},
                      "b": {"gap": 122.0, "catalyst": None, "says_none": False}},
            "FLAT": {"a": {"gap": 3.4, "catalyst": None, "says_none": False},
                     "b": {"gap": -0.04, "catalyst": None, "says_none": False}},
        }
        rows = {r["ticker"]: r for r in BX.gap_conflicts(views)}
        self.assertIn("FLIP", rows)
        self.assertTrue(rows["FLIP"]["sign_flip"])
        self.assertNotIn("NOISE", rows, "2 pp on a 120% gapper is pull-time noise")
        self.assertFalse(rows.get("FLAT", {}).get("sign_flip", False),
                         "+3.4 against -0.04 is a flat print, not a direction disagreement")

    def test_a_catalyst_explained_in_one_routine_and_not_another_is_listed(self):
        import build_exceptions as BX
        views = {"XIFR": {"NTRT #25": {"gap": 96.0, "catalyst": "Ares to acquire", "says_none": False},
                          "earnings #15": {"gap": 93.7, "catalyst": None, "says_none": True}}}
        rows = BX.catalyst_conflicts(views)
        self.assertEqual([r["ticker"] for r in rows], ["XIFR"])
        self.assertEqual(rows[0]["unexplained_in"], ["earnings #15"])

    def test_the_wilson_interval_matches_the_textbook_value(self):
        import build_scorecard as SC
        lo, hi = SC.wilson(5, 10)
        self.assertAlmostEqual(lo, 0.2366, places=3)
        self.assertAlmostEqual(hi, 0.7634, places=3)
        self.assertEqual(SC.wilson(0, 0), (None, None))

    def test_a_step_change_needs_separated_intervals(self):
        import build_scorecard as SC
        rows = [SC.rate_row("W1", 60, 100), SC.rate_row("W2", 5, 100), SC.rate_row("W3", 6, 100)]
        sh = SC.shifts(rows)
        self.assertEqual([(a["week"], b["week"]) for a, b in sh], [("W1", "W2")])

    def test_the_dashboard_cannot_be_broken_out_of_its_data_block(self):
        import build_dashboard as BD
        html = BD.render({"x": "</script><script>alert(1)</script>"})
        self.assertNotIn("</script><script>alert(1)", html)
        self.assertIn("<\\/script>", html)

    def test_the_reading_layer_builds_end_to_end_on_the_mini_repo(self):
        for name in ("build_ledger", "build_confirmation", "build_run_ledger",
                     "build_exceptions", "build_today", "build_scorecard", "build_dashboard"):
            self.assertEqual(run_builder(name, self.root), 0, name)
        d = os.path.join(self.root, "derived")
        self.assertTrue(os.path.exists(os.path.join(d, "2026-11-06", "today.md")))
        self.assertTrue(os.path.exists(os.path.join(d, "2026-11-06", "exceptions.md")))
        self.assertTrue(os.path.exists(os.path.join(d, "scorecard.md")))
        html = open(os.path.join(d, "dashboard", "index.html"), encoding="utf-8").read()
        self.assertIn('<script id="data" type="application/json">', html)
        today = open(os.path.join(d, "2026-11-06", "today.md"), encoding="utf-8").read()
        self.assertIn("## Fleet", today)
        self.assertIn("**Built:**", today)


class SourceHealth(BuilderCase):
    """The source-health view mines PROSE, and the three ways it used to be wrong.

    Measured 2027-01-01 on the first run: a share-price table row carrying "3,403%"
    was read as an HTTP 403, the company name "Block Inc" was read as "blocked", and
    "not a screener error" was counted as a failure. A view that reports a source as
    failing when it did not is worse than no view: it sends an operator to retire a
    source that works.
    """

    def _write(self, rel, text):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    def _rows(self):
        run_builder("build_source_health", self.root)
        path = os.path.join(self.root, "derived", "source-health.json")
        self.assertTrue(os.path.exists(path), "source-health.json was not written")
        return {r["source"]: r for r in json.load(open(path, encoding="utf-8"))}

    def test_a_failure_mention_is_counted_with_its_mode(self):
        self._write("daily-briefs/2026-11-05-pre-market.md",
                    "# Pre-market\n\n- The Cboe delayed-quote CDN answered HTTP 403 from this egress.\n")
        rows = self._rows()
        self.assertIn("Cboe delayed-quote CDN", rows)
        self.assertEqual(rows["Cboe delayed-quote CDN"]["top_mode"], "403")
        self.assertEqual(rows["Cboe delayed-quote CDN"]["days_failed"], 1)

    def test_a_table_row_is_data_not_prose(self):
        self._write("daily-briefs/2026-11-05-pre-market.md",
                    "# Pre-market\n\n| TICKER | CHANGE |\n|---|---|\n| SYRE | 3,403% |\n")
        self.assertEqual(self._rows(), {})

    def test_a_denied_failure_is_not_a_failure(self):
        self._write("daily-briefs/2026-11-05-pre-market.md",
                    "# Pre-market\n\n- outliers are thin books, not a screener error\n")
        self.assertEqual(self._rows(), {})

    def test_a_failure_belonging_to_another_source_is_not_counted(self):
        self._write("daily-briefs/2026-11-05-pre-market.md",
                    "# Pre-market\n\n- the AskTheDate calendar page (404) by the scanner, plus Yahoo and Seeking Alpha\n")
        self.assertEqual(self._rows(), {})

    def test_running_twice_produces_no_diff(self):
        self._write("daily-briefs/2026-11-05-pre-market.md",
                    "# Pre-market\n\n- The Cboe delayed-quote CDN answered HTTP 403 from this egress.\n")
        run_builder("build_source_health", self.root)
        first = snapshot(self.root)
        run_builder("build_source_health", self.root)
        self.assertEqual(first, snapshot(self.root), "a rebuild changed the output")


class YesterdayShortList(BuilderCase):
    def _write_brief(self, date, header, rows):
        path = os.path.join(self.root, "daily-briefs", date + "-pre-market.csv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(header)
            for row in rows:
                fh.write(row)

    def _read(self):
        rows = list(csv.DictReader(open(os.path.join(
            self.root, "derived", "2026-11-06", "yesterday-short-list.csv"),
            encoding="utf-8")))
        return {r["ticker"]: r for r in rows}

    def _write_ntrt(self, rows):
        """The gap brief's morning screen. Its presence is what makes the
        morning a morning the view covers."""
        os.makedirs(os.path.join(self.root, "ntrt"), exist_ok=True)
        with open(os.path.join(self.root, "ntrt", "2026-11-06.csv"), "w",
                  encoding="utf-8", newline="") as fh:
            fh.write("ticker,premarket_change_pct\n")
            for row in rows:
                fh.write(row)

    def _board_with_delta(self):
        """A third name on yesterday's board, so the sub-3% branch can run."""
        with open(os.path.join(self.root, "daily-screens", "2026-11-05",
                               "tier-a.csv"), "a", encoding="utf-8", newline="") as fh:
            fh.write("DELTA,stockbee,1,E,50.00,2.0,50.10,0.33,3000,"
                     "Health Technology,2026-11-04,mcp+tv\n")

    def test_each_name_is_gapping_under_the_line_or_absent(self):
        """The follow-up the two lists were never asked to answer.

        ACME is in yesterday's Tier-A and is gapping this morning, from the
        gap brief's band. DELTA is in yesterday's Tier-A and the morning brief
        quoted it UNDER the 3% line, so it is under the line, not a gap. BETA
        is in yesterday's Tier-A and no feed quoted it at all.
        """
        self._board_with_delta()
        self._write_ntrt(["ACME,8.00\n", "GAMMA,1.20\n"])
        self._write_brief("2026-11-06", "ticker,premarket_change_pct\n",
                          ["DELTA,1.20\n"])

        run_builder("build_yesterday_short_list", self.root)
        by = self._read()
        self.assertEqual(by.get("ACME", {}).get("status"), "gapping")
        self.assertEqual(by.get("DELTA", {}).get("status"), "under the line",
                         "a name the morning brief quoted under 3%% was not "
                         "under the line")
        self.assertEqual(by.get("BETA", {}).get("status"), "not in the feed")
        self.assertNotIn("GAMMA", by,
                         "a morning-only name was treated as yesterday's list")

    def test_the_row_names_the_feed_the_print_came_from(self):
        """A print without its feed is a number from nowhere.

        The feeds quote different slices of the tape, so a reader has to be
        able to see which one each row came from.
        """
        self._board_with_delta()
        self._write_ntrt(["ACME,8.00\n"])
        self._write_brief("2026-11-06", "ticker,premarket_change_pct\n",
                          ["DELTA,1.20\n"])

        run_builder("build_yesterday_short_list", self.root)
        by = self._read()
        self.assertIn("gap brief", by["ACME"]["source"])
        self.assertIn("brief's own screen", by["DELTA"]["source"])

    def test_the_brief_screen_is_read_under_either_percent_column(self):
        """The percent column is spelled two ways across the archive.

        `premarket_change_pct` on 2026-11-02 to 2026-11-04, `gap_pct` after.
        A name the brief quoted has to be found under either spelling.
        """
        self._board_with_delta()
        self._write_ntrt(["ACME,8.00\n"])
        self._write_brief("2026-11-06", "ticker,gap_pct\n", ["DELTA,1.20\n"])

        run_builder("build_yesterday_short_list", self.root)
        by = self._read()
        self.assertEqual(by.get("DELTA", {}).get("status"), "under the line",
                         "the `gap_pct` spelling was not read")

    def test_the_latest_feed_wins(self):
        """One name, three feeds, one print - and the reader is told which.

        The order is by clock, newest first: the pre-open tape's last
        checkpoint, the gap brief's band, the brief's own screen. "Was it
        gapping?" is answered by the most recent print, so a name that was
        +1.96% at 08:30 and +3.45% at 09:00 is gapping.
        """
        self._write_ntrt(["ACME,8.00\n"])
        self._write_brief("2026-11-06", "ticker,premarket_change_pct\n",
                          ["ACME,1.96\n"])

        run_builder("build_yesterday_short_list", self.root)
        by = self._read()
        self.assertEqual(float(by["ACME"]["morning_pct"]), 8.0,
                         "the gap brief's later print did not win")
        self.assertIn("gap brief", by["ACME"]["source"])


SETTLED_HEADER = ("| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | "
                  "Currency | Move vs avg daily | Ref close | Ref source | Ref asof | "
                  "Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |\n"
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")


def settled_row(ticker, market, settled, scan, delta=None):
    """One settled-table row. `scan=None` is a name with no 08:00 move."""
    if delta is None and scan is not None:
        delta = settled - scan
    return ("| %s | %s | XETR | 10 | %+.2f | %s | %s | EUR | 1.0x | 9.00 | "
            "yahoo_chart_daily | 2026-11-06 | 2026-11-09 | settled | none | — | — | "
            "no catalyst lookup (outside the per-run budget) |\n"
            % (ticker, market, settled,
               "—" if scan is None else "%+.2f" % scan,
               "—" if delta is None else "%+.2f" % delta))


class SettleDrift(BuilderCase):
    """The 08:00 ET EU/UK move against the 12:15 ET settled move.

    Fixture (session 2026-11-09), one row per path:
      AAA  -10.00 -> -12.50   extended  (|Δ| 2.50)
      BBB   +5.00 ->  +2.00   faded     (|Δ| 3.00)
      CCC   +3.00 ->  -1.50   reversed  (|Δ| 4.50)
      DDD   -4.00 ->  -4.40   held      (|Δ| 0.40)
      FFF      —  ->  -7.00   new at settle - no morning move, not compared
      EEE  +2.60 in the morning table, absent from the settled table
    """

    def _write(self, settled_rows, morning=True):
        path = os.path.join(self.root, "earnings", "2026-11-09-reactions-settled.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("# Earnings reaction scanner — 2026-11-09 (EU settlement pass)\n\n"
                     "- Status: `ok`\n\n## EU/UK — Settled table\n\n" + SETTLED_HEADER
                     + "".join(settled_rows) + "\n## Source health\n\n"
                     "- pipeline_version: 2026-11-09.1\n"
                     "- scan_to_settle: 4 rows compared with the 08:00 ET scan, median drift "
                     "3.00pp, max 4.50pp, 3 rows more than 1pp apart\n")
        if morning:
            with open(os.path.join(self.root, "earnings", "2026-11-09-reactions.md"), "w",
                      encoding="utf-8") as fh:
                fh.write("# Earnings reaction scanner — 2026-11-09\n\n"
                         "## EU/UK — Headline table\n\n"
                         "| Ticker | Market | Venue | Close | Chg % |\n|---|---|---|---|---|\n"
                         "| AAA | germany | XETR | 9 | -10.00 |\n"
                         "| BBB | germany | XETR | 9 | +5.00 |\n"
                         "| CCC | sweden | OMXSTO | 9 | +3.00 |\n"
                         "| DDD | sweden | OMXSTO | 9 | -4.00 |\n"
                         "| EEE | france | EURONEXT | 9 | +2.60 |\n\n"
                         "## AU (ASX) — Headline table\n\n")

    def _rows(self):
        return [settled_row("AAA", "germany", -12.50, -10.00),
                settled_row("BBB", "germany", 2.00, 5.00),
                settled_row("CCC", "sweden", -1.50, 3.00),
                settled_row("DDD", "sweden", -4.40, -4.00),
                settled_row("FFF", "germany", -7.00, None)]

    def _csv(self):
        return {r["ticker"]: r for r in csv.DictReader(open(os.path.join(
            self.root, "derived", "settle-drift.csv"), encoding="utf-8"))}

    def test_each_row_gets_its_path(self):
        self._write(self._rows())
        run_builder("build_settle_drift", self.root)
        rows = self._csv()
        self.assertEqual({t: r["path"] for t, r in rows.items()},
                         {"AAA": "extended", "BBB": "faded", "CCC": "reversed",
                          "DDD": "held"})
        self.assertEqual(rows["CCC"]["delta_pp"], "-4.5")

    def test_a_row_with_no_morning_move_is_not_compared(self):
        """FFF grew into the settled table; it has nothing to drift from."""
        self._write(self._rows())
        run_builder("build_settle_drift", self.root)
        self.assertNotIn("FFF", self._csv())

    def test_the_selection_gap_is_counted_not_hidden(self):
        """THE trap: a morning row that faded out of the settle table is never
        measured. The brief must count it (EEE) before the first table."""
        self._write(self._rows())
        run_builder("build_settle_drift", self.root)
        md = open(os.path.join(self.root, "derived", "settle-drift.md"),
                  encoding="utf-8").read()
        first_table = md.index("\n|")
        self.assertIn("1 of 5 morning EU/UK row(s) (20%) were not in the settled table",
                      md[:first_table], "the selection gap is not stated above the tables")
        self.assertIn("1 (EEE)", md, "the absent morning row is not named")

    def test_pooled_median_is_the_true_median(self):
        """|Δ| = 2.5, 3.0, 4.5, 0.4 -> the true median is 2.75. The artifact's
        own summary takes the upper-middle value (3.00); both are printed."""
        self._write(self._rows())
        run_builder("build_settle_drift", self.root)
        md = open(os.path.join(self.root, "derived", "settle-drift.md"),
                  encoding="utf-8").read()
        self.assertIn("| 1 | 4 | 2.75 | 4.50 | 3 (75.0%) | 1 / 1 / 1 / 1 |", md)
        self.assertIn("| 2026-11-09 | 4 | 2.75 | 3.00 |", md)

    def test_a_thin_market_is_marked_too_few_to_read(self):
        self._write(self._rows())
        run_builder("build_settle_drift", self.root)
        md = open(os.path.join(self.root, "derived", "settle-drift.md"),
                  encoding="utf-8").read()
        germany = next(l for l in md.splitlines() if l.startswith("| germany |"))
        self.assertIn("too few to read", germany)

    def test_a_missing_morning_file_is_said_so(self):
        """The compared rows come from the settled table's own `Move @08:00`
        column, so they survive - but the coverage count is unknown."""
        self._write(self._rows(), morning=False)
        run_builder("build_settle_drift", self.root)
        self.assertEqual(len(self._csv()), 4)
        md = open(os.path.join(self.root, "derived", "settle-drift.md"),
                  encoding="utf-8").read()
        self.assertIn("Morning artifact missing for 2026-11-09", md)
        self.assertIn("— (no morning file)", md)

    def test_a_published_delta_that_disagrees_is_flagged(self):
        rows = self._rows()
        rows[0] = settled_row("AAA", "germany", -12.50, -10.00, delta=-9.99)
        self._write(rows)
        run_builder("build_settle_drift", self.root)
        md = open(os.path.join(self.root, "derived", "settle-drift.md"),
                  encoding="utf-8").read()
        self.assertIn("1 row(s) whose published `Δ vs scan` disagrees", md)
        self.assertEqual(self._csv()["AAA"]["delta_pp"], "-2.5",
                         "the view must recompute Δ, not copy the published cell")


class Idempotence(BuilderCase):
    BUILDERS = ("build_persistence", "build_setups", "build_confirmation",
                "build_thesis_score", "build_run_ledger",
                "build_gap_reconciliation", "build_yesterday_short_list",
                "build_settle_drift", "build_source_health")

    def test_running_twice_produces_no_diff(self):
        """The property the post-merge hook depends on.

        A rebuild that changed nothing must write nothing, or the hook
        produces a diff on every merge.
        """
        SettleDrift._write(self, SettleDrift._rows(self))   # give it input
        for module in self.BUILDERS:
            run_builder(module, self.root)
        first = snapshot(self.root)
        for module in self.BUILDERS:
            run_builder(module, self.root)
        second = snapshot(self.root)
        self.assertEqual(first, second, "a rebuild changed the output")


def snapshot(root):
    """Every file under derived/, by path and content."""
    out = {}
    base = os.path.join(root, "derived")
    for dirpath, _dirs, files in os.walk(base):
        for f in files:
            p = os.path.join(dirpath, f)
            out[os.path.relpath(p, base)] = open(p, encoding="utf-8").read()
    return out


if __name__ == "__main__":
    unittest.main(verbosity=2)
