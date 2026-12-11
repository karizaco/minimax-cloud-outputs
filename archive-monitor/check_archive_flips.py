#!/usr/bin/env python3
"""Detect conversations that came BACK from the archive.

The platform's `archived` flag is a bare boolean with no provenance, so
"the user archived this" and "a retention sweep archived this" are
indistinguishable — and a client-side OPEN clears the flag (proven 2026-11-19:
a RENAME keeps an archived session archived, so only the open/message path
unarchives). This script is the backstop: it diffs the current UNARCHIVED list
against the archived baseline and reports any conversation that came back.

Usage
  python3 check_archive_flips.py --unarchived <file> [--archived <file>]
      <file> holds session ids, one per line (or comma-separated). The
      --unarchived list is required; --archived is optional and only used to
      confirm a candidate (an id in BOTH lists is not a flip).

  --update-baseline <file-of-archived-ids>
      rewrite the baseline from a fresh full archived list (id<TAB>title<TAB>kind).

Exit codes
  0 = no candidates (clean)
  1 = CANDIDATES to verify — the session_list views LAG the per-session flag
      (measured 2026-11-20: 16 candidates, ALL 16 archived:true per session_get),
      so VERIFY EVERY CANDIDATE with session_get before telling the user it came back
  2 = usage / baseline missing / the unarchived pull is stale
"""
import argparse
import os
import sys
import time

BASELINE = "/workspace/archive_baseline.tsv"


def read_ids(path):
    if not path or not os.path.exists(path):
        return set()
    out = set()
    with open(path) as fh:
        for line in fh:
            for tok in line.replace(",", " ").split():
                tok = tok.strip()
                if tok and not tok.startswith("#"):
                    out.add(tok)
    return out


def read_baseline(path):
    rows = {}
    if not os.path.exists(path):
        return rows
    with open(path) as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 3:
                rows[parts[0]] = (parts[1], parts[2])
            elif parts and parts[0]:
                rows[parts[0]] = ("", "unknown")
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--unarchived", required=False)
    ap.add_argument("--archived", required=False)
    ap.add_argument("--baseline", default=BASELINE)
    ap.add_argument("--update-baseline", default=None)
    ap.add_argument("--max-age-s", type=int, default=7200,
                    help="refuse a unarchived pull older than this (default 7200 s)")
    args = ap.parse_args()

    base = read_baseline(args.baseline)
    if not base:
        print(f"baseline missing or empty: {args.baseline}", file=sys.stderr)
        return 2

    if args.update_baseline:
        ids = read_ids(args.update_baseline)
        titles = {}
        with open(args.update_baseline) as fh:
            for line in fh:
                p = line.rstrip("\n").split("\t")
                if len(p) >= 2:
                    titles[p[0]] = p[1]
        with open(args.baseline, "w") as fh:
            for sid in sorted(ids):
                fh.write(f"{sid}\t{titles.get(sid, '')}\tunknown\n")
        print(f"baseline rewritten: {len(ids)} sessions -> {args.baseline}")
        return 0

    if not args.unarchived:
        print("nothing to do: pass --unarchived <file>", file=sys.stderr)
        return 2

    # A STALE pull must not be able to report a flip. Measured 2026-11-20: the baseline was
    # refreshed with 8 sessions that had just been ARCHIVED, while the unarchived file was
    # still the one from 6 h earlier — so all 8 were "in the baseline AND in the unarchived
    # file" and the detector reported 8 flips that had actually gone the OTHER way
    # (unarchived -> archived). The file must carry the epoch of its pull.
    max_age_s = args.max_age_s
    pulled = None
    try:
        with open(args.unarchived) as fh:
            first = fh.readline().strip()
        if first.startswith("# pulled_at_ms="):
            pulled = int(first.split("=", 1)[1])
    except (OSError, ValueError):
        pulled = None
    if pulled is None:
        print(f"STALE PULL: {args.unarchived} has no '# pulled_at_ms=' header — refusing to "
              "report flips from a pull of unknown age. Re-pull and write the header.")
        return 2
    age_s = (int(time.time() * 1000) - pulled) / 1000.0
    if age_s > max_age_s:
        print(f"STALE PULL: {args.unarchived} is {age_s/60:.0f} min old (max {max_age_s/60:.0f} "
              "min) — re-pull the unarchived list before reading flips.")
        return 2

    unarchived = read_ids(args.unarchived)
    archived = read_ids(args.archived)
    base_ids = set(base)

    flips = []
    for sid in sorted(unarchived & base_ids):
        if sid in archived:
            continue          # present in both lists -> not a flip
        title, kind = base[sid]
        flips.append((sid, title, kind))

    print(f"baseline: {len(base_ids)} archived sessions ({args.baseline})")
    print(f"currently unarchived: {len(unarchived)} (of which {len(unarchived & base_ids)} were in the baseline)")
    if not flips:
        print("RESULT: no archived conversation came back")
        return 0
    print(f"RESULT: {len(flips)} CANDIDATE(S) — verify EACH with session_get before "
          "reporting a flip:")
    for sid, title, kind in flips:
        tag = "USER-FACING" if kind == "manual" else kind.upper()
        print(f"  - {sid}  [{tag}]  {title}")
    manual = [f for f in flips if f[2] == "manual"]
    if manual:
        print(f"  ({len(manual)} of them are user-facing conversations the user archived by hand)")
    print("  NOTE (measured 2026-11-20): the session_list VIEWS LAG the per-session flag.")
    print("  session_list(archive_filter:'Unarchived') still listed 16 sessions that were")
    print("  already archived:true per session_get (their archive stamps ran 06:12-08:15 ET,")
    print("  the unarchived pull was 08:18 ET) ⇒ a candidate here is NOT a flip until")
    print("  session_get confirms archived:false for it.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
