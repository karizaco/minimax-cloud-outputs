#!/usr/bin/env python3
"""build_journal_view.py — publish the operator-journal family.

WHAT THIS DOES
--------------
Turns a DERIVED journal view (produced upstream, outside this repo, from the
journal itself plus daily price history) into the published artifacts of the
`operator-journal/` family:

    setups-journal.csv     the view itself, with the free-text columns
                           emptied - see REDACTION below
    setup-archetypes.csv   the archetype vocabulary, derived from the view
    schema.csv             the column contract, copied verbatim
    _manifest.json         the provenance record

THE PUBLISHED VIEW IS A CONTRACT, NOT A COPY
--------------------------------------------
The spreadsheet is the upstream source of truth, so the published view is
NOT a copy of the enriched file: it is the journal OWNER's columns, plus
the fleet's verdict on each entry, plus the provenance of how the row was
resolved. The enrichment computes far more than that, and the extra
parameters are internal machinery - they exist to produce the verdict, and a
reader cannot use them.

So the builder publishes a fixed, named contract (see PUBLISH_COLUMNS
below), in a fixed order, and drops everything else - naming every dropped
column in the manifest, with a count. The audit trail (the features a
verdict READS) is published only when `--with-verdict-inputs` is passed.

A contract column that is missing from the input is a HARD ERROR. A
published field that silently vanishes is worse than a build that refuses
to run.

WHY THE INPUT IS NOT IN THIS REPO
---------------------------------
The input is the trading journal itself. It is private, it is not
published, and this builder is the step where a private input becomes a public
artifact. The upstream derivation (price history -> per-entry features -> the
suite's branch verdicts) runs outside this repo; this builder is deliberately
offline and deterministic so that the published bytes can be reproduced and
checked without a network or the private input.

REDACTION
---------
Five columns carry the journal owner's own PROSE and are emptied before
publication:

    comment       free-text notes - their words about a setup, sizing notes,
                  references to private communities
    notes_raw     the journal's own scratch column - the one with no header
    outcome_note  parsed out of the comment
    catalyst_text the owner's catalyst description
    theme         the owner's theme

Every one of those columns is present-and-empty, never dropped: dropping one
would move every column after it and break the schema. The derived columns
ARE the finding and are published as they stand - they are what says whether
a published screen would have covered a historical entry.

The redaction is counted, not silent. `_manifest.json` records how many rows
carried each emptied column, and the narrative brief publishes the same
counts, so a reader can see what was removed rather than infer it.

TWO COLUMNS THAT USED TO BE EMPTIED
------------------------------------
`setup_raw` (623 rows - the raw setup label as the owner wrote it) and
`co_traders` (28 rows - the co-trader or setup family an entry came from)
were emptied in the first publication. The owner decided on 2026-12-01 that
neither is sensitive, and the redaction was guarding nothing: those cells
were already fetchable from the repository's history by SHA, and the
published `setup-archetypes.csv` already names the same families. They are
published as they stand.

The archetype vocabulary still keeps its counts and does not list the
spellings: `distinct_labels` records how many spellings each archetype
collapsed. The counts are computed on the input, before any redaction, so
they stay true.

USAGE
-----
    python3 scripts/build_journal_view.py \
        --input  /path/to/enriched-journal.csv \
        --schema /path/to/column-contract.csv \
        --out    operator-journal

Stdlib only. No network. Idempotent: the same input produces the same bytes.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import sys

# The columns emptied before publication. Present-and-empty, never dropped:
# dropping one would move every column after it and break the schema.
#
# `notes_raw` is the journal's own 18th column, which has no header in the
# source file; `outcome_note` is parsed out of the comment; `catalyst_text`
# and `theme` are the owner's own words about the entry. All five carry the
# journal owner's own PROSE and none of it is published.
#
# `setup_raw` and `co_traders` were on this list until 2026-12-01 and are
# NOT on it now: the owner decided neither is sensitive, and the redaction
# guarded nothing - those cells were fetchable from the repository's history
# by SHA, and the published archetype vocabulary already names the families.
REDACT_COLUMNS = ("comment", "notes_raw", "outcome_note", "catalyst_text",
                  "theme")

# ---------------------------------------------------------------------------
# THE PUBLISHED COLUMN CONTRACT
# ---------------------------------------------------------------------------
# The spreadsheet is the upstream source of truth. The published view is
# therefore the journal OWNER's columns, plus what the fleet adds to them:
# the branch verdict on each entry and the provenance of how the row was
# resolved. Everything else the enrichment computes is internal machinery -
# it exists to produce the verdict, and a reader cannot use it.
#
# Four groups:
#
#   owner       the journal owner's own columns. These are the spine of the
#               view and they are what the spreadsheet supplies.
#   verdict     the fleet's branch verdicts on this entry.
#   provenance  where the row came from and how it was resolved.
#   input       a feature a published verdict READS - the audit trail, so a
#               reader can re-derive the verdict instead of taking it on
#               trust. NOT published by default; `--with-verdict-inputs`
#               publishes it.
#
# WHY A CONTRACT AND NOT A LIST OF EXCLUSIONS
# -------------------------------------------
# An exclusion list says what to throw away and leaves the published set
# implicit. A contract says exactly what ships, in what order, and why. It
# is also checkable: a contract column that is missing from the INPUT is a
# HARD ERROR, because a published field that silently vanishes is worse
# than a build that refuses to run.
OWNER_COLUMNS = (
    ("ticker", "the symbol"),
    ("exchange", "the venue"),
    ("row_type", "trade | watchlist | annual_list - the machine-readable row kind"),
    ("traded", "the journal owner's own flag"),
    ("setup_raw", "the raw setup label as the owner wrote it - PUBLISHED"),
    ("archetype", "the canonical setup class"),
    ("archetype_source", "the stylist family the archetype came from"),
    ("auto_label", "the auto-assigned label"),
    ("auto_label_conf", "its confidence"),
    ("auto_label_basis", "how the label was reached"),
    ("rating", "the journal owner's own rating"),
    ("comment", "the journal owner's own notes - EMPTIED"),
    ("co_traders", "the co-trader or setup family the entry came from - PUBLISHED"),
    ("notes_raw", "the journal's own scratch column - EMPTIED"),
    ("joplin", "the Joplin flag"),
    ("entry_date_raw", "the date as the owner wrote it"),
    ("entry_date", "the normalised date"),
    ("date_quality", "exact | year_only | missing"),
    ("entry_time", "open | orh_5m | orh_1m | close | next_session_open"),
    ("entry_price", "the fill"),
    ("stop_level", "the stop"),
    ("stop_rule", "body_low | shadow_low | low_of_day | 1x_ADR | ma | other"),
    ("exit_date", "the exit date"),
    ("exit_price", "the exit price"),
    ("exit_reason", "why it was closed"),
    ("outcome", "HELD | BROKE | PARTIAL | UNJUDGED"),
    ("days", "the holding period"),
    ("$ move", "the move in dollars"),
    ("S/L", "the move in percent"),
    ("RRR", "the reward-to-risk"),
    ("outcome_note", "parsed out of the comment - EMPTIED"),
    ("catalyst_text", "the owner's catalyst description - EMPTIED"),
    ("catalyst_date", "the catalyst's date"),
    ("theme", "the owner's theme - EMPTIED"),
    ("driver_class", "the closed 10-class driver vocabulary"),
    ("sector", "the sector"),
    ("industry", "the industry"),
    ("mcap_M", "the market cap in millions"),
    ("pe_ttm", "the trailing P/E"),
    ("name", "the company name"),
    ("currency", "the trading currency"),
    ("adr_pct_20d", "the owner's ADR% column, backfilled from price history"),
)

VERDICT_COLUMNS = (
    ("screen_branches", "the branches this entry satisfies"),
    ("screen_count", "how many"),
    ("screen_branch_basis", "how the verdict was reached"),
    ("screen_mcap_gate", "whether the market-cap gate applied"),
    ("bonde_reversal_pass", "the Bonde reversal verdict"),
    ("bonde_reversal_fails", "which reversal legs failed"),
    ("screen_basis", "the currency basis the verdict was computed on"),
)

PROVENANCE_COLUMNS = (
    ("entry_date_actual", "the session the entry was mapped to"),
    ("entry_offset_days", "how far the entry was from that session"),
    ("resolution_status", "enriched | no_date | no_history_match | unresolved_symbol"),
    ("venue_verified", "the symbol was matched against the venue"),
    ("local_currency", "the local currency"),
    ("fx_rate_local_per_usd", "the FX rate used"),
    ("fx_rate_date", "the FX rate's date"),
    ("fx_source", "where the FX rate came from"),
    ("yahoo_symbol", "the resolved symbol"),
    ("yahoo_exchange", "the resolved exchange"),
)

# The audit trail: every feature a published verdict READS. The set was
# re-measured against the matcher's predicates, not chosen by taste - and
# the measurement found that `close_20d_ago` (the F8_trend gate's input) was
# computed but never written, so the verdict shipped without one of the
# numbers that produced it.
VERDICT_INPUT_COLUMNS = (
    ("entry_close", "the entry close"),
    ("entry_open", "the entry open"),
    ("entry_low", "the entry low"),
    ("vol", "the entry volume"),
    ("prior_close", "the close before the entry"),
    ("prev_volume", "the volume before the entry"),
    ("close_1d_ago", "the close at E-1"),
    ("close_2d_ago", "the close at E-2"),
    ("close_3d_ago", "the close at E-3"),
    ("close_4d_ago", "the close at E-4"),
    ("close_5d_ago", "the close at E-5"),
    ("close_6d_ago", "the close at E-6"),
    ("close_20d_ago", "the close at E-20 - the F8_trend gate's input"),
    ("close_21d_ago", "the close at E-21"),
    ("close_22d_ago", "the close at E-22"),
    ("close_40d_ago", "the close at E-40"),
    ("close_63d_ago", "the close at E-63"),
    ("close_126d_ago", "the close at E-126"),
    ("close_252d_ago", "the close at E-252"),
    ("high_1d_ago", "the high at E-1"),
    ("high_2d_ago", "the high at E-2"),
    ("high_3d_ago", "the high at E-3"),
    ("high_4d_ago", "the high at E-4"),
    ("low_1d_ago", "the low at E-1"),
    ("low_2d_ago", "the low at E-2"),
    ("low_3d_ago", "the low at E-3"),
    ("low_4d_ago", "the low at E-4"),
    ("sma5", "the 5-session mean"),
    ("sma10", "the 10-session mean"),
    ("sma50", "the 50-session mean"),
    ("atr_7d", "the 7-session ATR"),
    ("atr_65d", "the 65-session ATR"),
    ("adv30", "the 30-session average volume"),
    ("avg_volume_50d", "the 50-session average volume"),
    ("adr_pct_20d", "the 20-session ADR%"),
    ("max_high_10d", "the highest high of the last 10 sessions"),
    ("min_low_10d", "the lowest low of the last 10 sessions"),
    ("prior_peak_vol", "the prior volume peak"),
    ("prior_peak_close", "the prior close peak"),
    ("base_high_10d", "the base's high"),
    ("dcr", "the close's location in the day's range"),
    ("body_ratio", "the body's share of the range"),
    ("lower_shadow", "the lower shadow"),
    ("upper_shadow", "the upper shadow"),
    ("low5_prev", "the 5-session low before the entry"),
    ("low5_incl", "the 5-session low including the entry"),
    ("adv_dollar_20d", "the 20-session average dollar volume, USD"),
    ("adv_dollar_20d_local", "the 20-session average dollar volume, local"),
    ("entry_close_usd", "the entry close in USD"),
)

# The groups, in publication order.
CONTRACT_GROUPS = (
    ("owner", OWNER_COLUMNS),
    ("verdict", VERDICT_COLUMNS),
    ("provenance", PROVENANCE_COLUMNS),
)


def contract(with_verdict_inputs: bool = False):
    """The ordered (column, group, reason) contract for the published view.

    With `with_verdict_inputs` the audit trail is published too; without it,
    the audit columns are internal and are listed in the manifest's dropped
    set instead - named, with a count, so nothing is hidden.
    """
    out = []
    for group, cols in CONTRACT_GROUPS:
        for name, reason in cols:
            out.append((name, group, reason))
    if with_verdict_inputs:
        for name, reason in VERDICT_INPUT_COLUMNS:
            out.append((name, "input", reason))
    return out


# Columns published as the archetype vocabulary, in order. `labels` is not one
# of them: the spelling list is the owner's private shorthand, so only the
# count of distinct spellings (`distinct_labels`) is published.
ARCHETYPE_COLS = ("archetype", "source_family", "rows", "distinct_labels")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_rows(path: str):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def build_archetypes(rows):
    """archetype -> (source_family, rows, distinct label count).

    Called with the INPUT rows, not the redacted ones: the count of distinct
    spellings is an aggregate statistic and it has to be counted before the
    spellings are emptied, or every archetype would report zero labels. The
    spelling strings themselves are never returned - they are the owner's
    private shorthand and they are not published.
    """
    fam, labels, counts = {}, {}, {}
    for r in rows:
        a = (r.get("archetype") or "").strip()
        if not a:
            continue
        counts[a] = counts.get(a, 0) + 1
        fam.setdefault(a, (r.get("archetype_source") or "").strip())
        s = (r.get("setup_raw") or "").strip()
        if s:
            labels.setdefault(a, set()).add(s)
    out = []
    for a in sorted(counts, key=lambda x: (-counts[x], x)):
        out.append({
            "archetype": a,
            "source_family": fam.get(a, ""),
            "rows": counts[a],
            "distinct_labels": len(labels.get(a, ())),
        })
    return out


def build_manifest(fieldnames, rows, out_dir, files, redactions, source, schema_src,
                   redacted_rows=0, per_column=None, published=None, dropped=None,
                   branch_set=None):
    """
    The provenance record.

    `redacted_rows` is counted on the INPUT, before the redaction is applied -
    counting it afterwards would always report zero, and a provenance record
    that reports zero for a redaction that removed 76 notes is worse than no
    record at all. `per_column` carries the same count for each emptied
    column separately.

    `published` is the column contract that was applied, and `dropped` names
    every column of the input that did NOT ship - with a count. A dropped
    column that is not named is a silent loss; a gap is a statement about an
    artifact, so the artifact's absence has to be stated too.
    """
    per_column = per_column or {}
    covered = {}
    for c in fieldnames:
        n = sum(1 for r in rows if (r.get(c) or "").strip())
        covered[c] = {"filled": n, "of": len(rows),
                      "pct": round(100.0 * n / len(rows), 1) if rows else 0.0}
    manifest = {
        "_schema": "operator-journal-manifest-v1",
        "built_by": "scripts/build_journal_view.py",
        "source": {
            "input": os.path.basename(source),
            "input_sha256": sha256_file(source),
            "schema": os.path.basename(schema_src),
            "schema_sha256": sha256_file(schema_src),
            "origin": "the trading journal itself, enriched upstream "
                      "with daily price history; the spreadsheet is the "
                      "upstream source of truth and the private input is not "
                      "published",
        },
        "rows": len(rows),
        "columns": len(fieldnames),
        "files": files,
        "redaction": {
            "columns_emptied": list(REDACT_COLUMNS),
            "rows_affected": redacted_rows,
            "per_column": per_column,
            "note": "the journal owner's own PROSE - the free-text comment, "
                    "the scratch column, the outcome note and the "
                    "catalyst/theme text - is emptied before publication; "
                    "the columns are kept so the schema does not move; the "
                    "raw setup label and the co-trader name are PUBLISHED "
                    "(the owner's decision of 2026-12-01 - the redaction "
                    "guarded nothing, because those cells were already "
                    "fetchable from the repository's history by SHA); the "
                    "archetype spelling list is not published either, only "
                    "the count of distinct spellings",
        },
        "coverage": covered,
    }
    if published is not None:
        groups = {}
        for name, group, reason in published:
            groups.setdefault(group, []).append(name)
        manifest["publish_contract"] = {
            "published_columns": [p[0] for p in published],
            "groups": groups,
            "count": len(published),
        }
    if dropped is not None:
        manifest["columns_dropped"] = {
            "count": len(dropped),
            "columns": list(dropped),
            "reason": "not part of the published contract: the published view "
                      "is the journal owner's own columns plus the branch "
                      "verdict and its provenance, not the full enriched "
                      "parameter set",
        }
    if branch_set is not None:
        # recorded verbatim: the builder does not know what a branch is, and
        # it must not invent a claim about what ships.
        manifest["branch_set"] = branch_set
    return manifest


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", required=True, help="the derived journal view (private)")
    ap.add_argument("--schema", required=True, help="the column-contract CSV")
    ap.add_argument("--out", required=True, help="output directory, repo-relative")
    ap.add_argument("--with-verdict-inputs", action="store_true",
                    help="also publish the audit trail: every feature a "
                         "published verdict READS. Off by default - the "
                         "published view is the owner's columns plus the "
                         "verdict and its provenance.")
    ap.add_argument("--branches-file",
                    help="JSON file recording WHICH branch definitions the "
                         "verdicts were measured against. The builder does "
                         "not interpret it; it records it in the manifest, "
                         "so the published artifact says what it measures.")
    ap.add_argument("--no-clean", action="store_true",
                    help="do not remove an existing output directory first")
    args = ap.parse_args(argv)

    for p in (args.input, args.schema):
        if not os.path.exists(p):
            print("input not found: %s" % p, file=sys.stderr)
            return 2

    fieldnames, rows = read_rows(args.input)

    # --- the branch set the verdicts were measured against -----------------
    # A verdict is only meaningful against a known set of branch definitions.
    # The builder does not interpret this file; it records it, so a reader of
    # the published artifact can see exactly which screens produced the
    # numbers - and whether those screens ship.
    branch_set = None
    if args.branches_file:
        if not os.path.exists(args.branches_file):
            print("branches file not found: %s" % args.branches_file,
                  file=sys.stderr)
            return 2
        with open(args.branches_file, encoding="utf-8") as f:
            branch_set = json.load(f)

    # --- the contract ------------------------------------------------------
    published = contract(with_verdict_inputs=args.with_verdict_inputs)
    selected = [p[0] for p in published]
    missing = [c for c in selected if c not in fieldnames]
    if missing:
        # A published field that silently vanishes is worse than a build
        # that refuses to run. Say exactly which ones are missing.
        print("the input is missing %d contract column(s): %s" %
              (len(missing), ", ".join(missing)), file=sys.stderr)
        print("the published view's shape is a contract, not a copy of the "
              "input; fix the upstream build", file=sys.stderr)
        return 3
    dropped = [c for c in fieldnames if c not in set(selected)]

    # The builder owns the files it generates and NOTHING else. The narrative
    # brief is authored in place and the client-safe twin is rendered into the
    # family by scripts/render_client_safe.py, so wiping the directory would
    # delete work this builder does not own.
    os.makedirs(args.out, exist_ok=True)
    owned = ("setups-journal.csv", "setup-archetypes.csv", "schema.csv",
             "_manifest.json")
    for name in owned:
        p = os.path.join(args.out, name)
        if os.path.exists(p):
            os.remove(p)

    # --- the redacted view ------------------------------------------------
    redacted = []
    for r in rows:
        rec = dict(r)
        for c in REDACT_COLUMNS:
            if c in rec:
                rec[c] = ""
        redacted.append(rec)
    view_path = os.path.join(args.out, "setups-journal.csv")
    with open(view_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=selected, extrasaction="ignore")
        w.writeheader()
        for r in redacted:
            w.writerow(r)

    # --- the archetype vocabulary ----------------------------------------
    # Built from the INPUT rows: the distinct-spelling counts are aggregates
    # and they have to be counted before the labels are emptied.
    arch_path = os.path.join(args.out, "setup-archetypes.csv")
    archs = build_archetypes(rows)
    with open(arch_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ARCHETYPE_COLS), extrasaction="ignore")
        w.writeheader()
        for a in archs:
            w.writerow(a)

    # --- the column contract ----------------------------------------------
    schema_path = os.path.join(args.out, "schema.csv")
    shutil.copyfile(args.schema, schema_path)

    # --- the provenance record --------------------------------------------
    files = {
        "view": "setups-journal.csv",
        "archetypes": "setup-archetypes.csv",
        "schema": "schema.csv",
        "narrative": "setups-journal.md",
        "client_safe_twin": "derived/client-safe/operator-journal/setups-journal.md",
    }
    affected = sum(1 for r in rows
                   if any((r.get(c) or "").strip() for c in REDACT_COLUMNS))
    per_column = {c: sum(1 for r in rows if (r.get(c) or "").strip())
                  for c in REDACT_COLUMNS}
    manifest = build_manifest(selected, redacted, args.out, files,
                              REDACT_COLUMNS, args.input, args.schema,
                              redacted_rows=affected, per_column=per_column,
                              published=published, dropped=dropped,
                              branch_set=branch_set)
    # Hash what this builder wrote. The narrative is authored prose and the
    # client-safe twin is rendered by scripts/render_client_safe.py - both are
    # named here so the inventory is complete, and hashed when present.
    for name, rel in list(files.items()):
        # A path may be relative to the family (the files this builder owns) or
        # to the repo root (the client-safe twin, which the house renderer
        # writes under derived/client-safe/). Try both.
        path = next((c for c in (os.path.join(args.out, rel), rel)
                     if os.path.exists(c)), os.path.join(args.out, rel))
        if os.path.exists(path):
            manifest["files"][name + "_sha256"] = sha256_file(path)
        else:
            manifest["files"][name + "_sha256"] = None
            manifest["files"][name + "_written_by"] = (
                "authored, not generated" if name == "narrative"
                else "scripts/render_client_safe.py")
    with open(os.path.join(args.out, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
        f.write("\n")

    print("built %s: %d rows x %d published columns "
          "(%d columns of the input dropped), %d redacted rows (%s), "
          "%d archetypes"
          % (args.out, len(rows), len(selected), len(dropped),
             manifest["redaction"]["rows_affected"],
             ", ".join("%s=%d" % (c, n) for c, n in per_column.items()),
             len(archs)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
