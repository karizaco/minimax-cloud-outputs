#!/usr/bin/env python3
"""build_journal_view.py — publish the operator-journal family.

WHAT THIS DOES
--------------
Turns a DERIVED journal view (produced upstream, outside this repo, from the
operator's private journal plus daily price history) into the published
artifacts of the `operator-journal/` family:

    setups-journal.csv     the view itself, with the free-text `comment`
                           column emptied - see REDACTION below
    setup-archetypes.csv   the archetype vocabulary, derived from the view
    schema.csv             the column contract, copied verbatim
    _manifest.json         the provenance record

WHY THE INPUT IS NOT IN THIS REPO
---------------------------------
The input is the operator's own trading journal. It is private, it is not
published, and this builder is the step where a private input becomes a public
artifact. The upstream derivation (price history -> per-entry features -> the
suite's branch verdicts) runs outside this repo; this builder is deliberately
offline and deterministic so that the published bytes can be reproduced and
checked without a network or the private input.

REDACTION
---------
The `comment` column holds the operator's free-text notes: their own words
about a setup, their sizing notes, and references to private communities.
Those are redacted before publication - the column stays, so the schema does
not move, and its values are emptied. Every other column is published as it
stands, because the derived columns ARE the finding: they are what says
whether a published screen would have covered a historical entry.

The redaction is counted, not silent. `_manifest.json` records how many rows
carried a comment, and the narrative brief publishes the same count in its
coverage table, so a reader can see what was removed rather than infer it.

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

# The column emptied before publication. Present-and-empty, never dropped:
# dropping it would move every column after it and break the schema.
REDACT_COLUMNS = ("comment",)

# Columns published as the archetype vocabulary, in order.
ARCHETYPE_COLS = ("archetype", "source_family", "rows", "distinct_labels", "labels")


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


def build_archetypes(fieldnames, rows):
    """archetype -> (source_family, rows, distinct labels, labels joined)."""
    fam, labels = {}, {}
    counts = {}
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
        labs = sorted(labels.get(a, ()))
        out.append({
            "archetype": a,
            "source_family": fam.get(a, ""),
            "rows": counts[a],
            "distinct_labels": len(labs),
            "labels": " | ".join(labs),
        })
    return out


def build_manifest(fieldnames, rows, out_dir, files, redactions, source, schema_src,
                   redacted_rows=0):
    """The provenance record.

    `redacted_rows` is counted on the INPUT, before the redaction is applied -
    counting it afterwards would always report zero, and a provenance record
    that reports zero for a redaction that removed 76 notes is worse than no
    record at all.
    """
    covered = {}
    for c in fieldnames:
        n = sum(1 for r in rows if (r.get(c) or "").strip())
        covered[c] = {"filled": n, "of": len(rows),
                      "pct": round(100.0 * n / len(rows), 1) if rows else 0.0}
    return {
        "_schema": "operator-journal-manifest-v1",
        "built_by": "scripts/build_journal_view.py",
        "source": {
            "input": os.path.basename(source),
            "input_sha256": sha256_file(source),
            "schema": os.path.basename(schema_src),
            "schema_sha256": sha256_file(schema_src),
            "origin": "the operator's private trading journal, enriched upstream "
                      "with daily price history; the private input is not published",
        },
        "rows": len(rows),
        "columns": len(fieldnames),
        "files": files,
        "redaction": {
            "columns_emptied": list(REDACT_COLUMNS),
            "rows_affected": redacted_rows,
            "note": "the free-text comment column is emptied before publication; "
                    "the column is kept so the schema does not move",
        },
        "coverage": covered,
    }


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", required=True, help="the derived journal view (private)")
    ap.add_argument("--schema", required=True, help="the column-contract CSV")
    ap.add_argument("--out", required=True, help="output directory, repo-relative")
    ap.add_argument("--no-clean", action="store_true",
                    help="do not remove an existing output directory first")
    args = ap.parse_args(argv)

    for p in (args.input, args.schema):
        if not os.path.exists(p):
            print("input not found: %s" % p, file=sys.stderr)
            return 2

    fieldnames, rows = read_rows(args.input)
    missing = [c for c in REDACT_COLUMNS if c not in fieldnames]
    if missing:
        print("input has no %s column - nothing to redact, but the published "
              "schema will differ" % ", ".join(missing), file=sys.stderr)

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
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for r in redacted:
            w.writerow(r)

    # --- the archetype vocabulary ----------------------------------------
    arch_path = os.path.join(args.out, "setup-archetypes.csv")
    archs = build_archetypes(fieldnames, redacted)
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
    manifest = build_manifest(fieldnames, redacted, args.out, files,
                              REDACT_COLUMNS, args.input, args.schema,
                              redacted_rows=affected)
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

    print("built %s: %d rows x %d columns, %d redacted rows, %d archetypes"
          % (args.out, len(rows), len(fieldnames),
             manifest["redaction"]["rows_affected"], len(archs)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
