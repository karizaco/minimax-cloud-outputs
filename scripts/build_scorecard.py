#!/usr/bin/env python3
"""Scorecard - are the routines' calls holding up, week by week, and how sure can we be?

Why: the outcome views exist (`thesis-score`, `setup-journal`, `settle-drift`,
`run-ledger`) but each prints one pooled headline over the whole archive - "HELD rate
26.0%" - with the sample size in a different section and no sense of whether the number
is moving. A reader cannot tell a trend from noise, or a 30-row week from a 300-row one.

This view re-reads the CSVs those builders already publish (it recomputes nothing they
decide) and prints, per ISO week:

  * fleet reliability  - scheduled routine-days published on schedule, from run-ledger
  * thesis verdicts    - the invalidation contract's HELD rate, with its Wilson 95% interval
  * setup journal      - the share of published setups whose next session closed up
  * settle drift       - the share of EU/UK rows that moved > 1 pp between 08:00 and 12:15 ET
  * reading load       - words of narrative markdown the fleet published per session

Every rate carries its n and its interval. A week with fewer than MIN_N rows is printed
and marked `thin`; it is never ranked or compared.

  python3 scripts/build_scorecard.py
  python3 scripts/build_scorecard.py --check
"""
import datetime
import math
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joinlib as J  # noqa: E402

OUT_ROOT = "derived"
MIN_N = 20
Z = 1.96

NARRATIVE_FAMILIES = ("daily-briefs", "daily-screens", "earnings", "us-stocks-in-play", "ntrt",
                      "preopen-feed", "options-flow", "cross-asset", "asia-pre-market",
                      "international-eod", "us-eod", "macro-calendar", "weekly", "catalog")


def iso_week(date):
    try:
        y, w, _ = datetime.date.fromisoformat(date).isocalendar()
    except (ValueError, TypeError):
        return None
    return "%d-W%02d" % (y, w)


def wilson(k, n):
    """The Wilson score interval for k successes in n trials (None when n == 0)."""
    if n == 0:
        return None, None
    p = k / n
    den = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / den
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


def rate_row(week, k, n, extra=None):
    lo, hi = wilson(k, n)
    row = {"week": week, "n": n, "k": k,
           "rate": (k / n) if n else None, "lo": lo, "hi": hi, "thin": n < MIN_N}
    if extra:
        row.update(extra)
    return row


def csv(rel):
    p = os.path.join(J.REPO, rel)
    return J.read_csv_rows(p) if os.path.exists(p) else []


def reliability():
    weeks = {}
    for r in csv("derived/run-ledger.csv"):
        st = r.get("state")
        if st not in ("published", "missing"):
            continue
        w = iso_week(r.get("date")) or (r.get("date") if "-W" in (r.get("date") or "") else None)
        if not w:
            continue
        d = weeks.setdefault(w, [0, 0])
        d[1] += 1
        if st == "published":
            d[0] += 1
    return [rate_row(w, k, n) for w, (k, n) in sorted(weeks.items())]


def thesis():
    weeks = {}
    for r in csv("derived/thesis-score.csv"):
        if r.get("contract") != "invalidation":
            continue
        v = (r.get("verdict") or "").upper()
        if v not in ("HELD", "BROKE", "PARTIAL"):
            continue
        w = iso_week(r.get("brief_date"))
        if not w:
            continue
        d = weeks.setdefault(w, [0, 0, set()])
        d[1] += 1
        d[2].add(r.get("brief"))
        if v == "HELD":
            d[0] += 1
    return [rate_row(w, k, n, {"briefs": len(b)}) for w, (k, n, b) in sorted(weeks.items())]


def setups():
    weeks = {}
    for r in csv("derived/setup-journal.csv"):
        chg = J.to_float(r.get("entry_close_change_pct"))
        if chg is None:
            continue
        w = iso_week(r.get("published_on"))
        if not w:
            continue
        weeks.setdefault(w, []).append(chg)
    out = []
    for w, xs in sorted(weeks.items()):
        out.append(rate_row(w, sum(1 for x in xs if x > 0), len(xs),
                            {"median": statistics.median(xs)}))
    return out


def drift():
    weeks = {}
    for r in csv("derived/settle-drift.csv"):
        a = J.to_float(r.get("abs_drift_pp"))
        if a is None:
            continue
        w = iso_week(r.get("date"))
        if not w:
            continue
        d = weeks.setdefault(w, [0, 0, 0])
        d[1] += 1
        if a > 1.0:
            d[0] += 1
        if (r.get("path") or "") in ("faded", "reversed"):
            d[2] += 1
    return [rate_row(w, k, n, {"faded_or_reversed": f}) for w, (k, n, f) in sorted(weeks.items())]


def reading_load():
    """Words of narrative markdown per session date (skip markers and derived/ excluded)."""
    per_day = {}
    for fam in NARRATIVE_FAMILIES:
        root = os.path.join(J.REPO, fam)
        if not os.path.isdir(root):
            continue
        for dirpath, _dirs, files in os.walk(root):
            if "_raw" in dirpath or "_pipeline" in dirpath:
                continue
            for f in files:
                if not f.endswith(".md") or "SKIPPED" in f or f.startswith("_"):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, f), J.REPO).replace(os.sep, "/")
                m = re.search(r"(20\d{2}-\d{2}-\d{2})", rel)
                if not m:
                    continue
                try:
                    with open(os.path.join(dirpath, f), encoding="utf-8", errors="replace") as fh:
                        words = len(fh.read().split())
                except OSError:
                    continue
                d = per_day.setdefault(m.group(1), [0, 0])
                d[0] += 1
                d[1] += words
    days = [{"date": d, "files": v[0], "words": v[1], "minutes": round(v[1] / 250)}
            for d, v in sorted(per_day.items())
            if datetime.date.fromisoformat(d).weekday() < 5 and v[0] >= 5]
    weeks = {}
    for x in days:
        weeks.setdefault(iso_week(x["date"]), []).append(x["words"])
    weekly = [{"week": w, "sessions": len(v), "median_words": int(statistics.median(v)),
               "median_minutes": round(statistics.median(v) / 250)} for w, v in sorted(weeks.items())]
    return days, weekly


def build():
    days, weekly_load = reading_load()
    return {"_schema": "scorecard-v1", "min_n": MIN_N,
            "reliability": reliability(), "thesis": thesis(), "setups": setups(),
            "drift": drift(), "reading_load_days": days, "reading_load_weeks": weekly_load}


def _pct(x):
    return "—" if x is None else "%.0f%%" % (100 * x)


def _ci(r):
    if r["lo"] is None:
        return "—"
    return "%s-%s" % (_pct(r["lo"]), _pct(r["hi"]))


def shifts(rows):
    """Weeks whose interval does not overlap the previous non-thin week's: a real change
    in the rate, which a reader should explain before reading it as performance."""
    out, prev = [], None
    for r in rows:
        if r["thin"] or r["lo"] is None:
            continue
        if prev and (r["lo"] > prev["hi"] or r["hi"] < prev["lo"]):
            out.append((prev, r))
        prev = r
    return out


def _shift_note(L, rows, what):
    sh = shifts(rows)
    if not sh:
        L.append("No week's interval separates from the week before it: the %s is not shown to "
                 "have moved." % what)
    else:
        parts = ["%s (%s) → %s (%s)" % (a["week"], _pct(a["rate"]), b["week"], _pct(b["rate"]))
                 for a, b in sh]
        L.append("**Step change%s:** %s. The intervals do not overlap, so the %s really moved "
                 "there. Before reading it as performance, check whether the routine's own rule "
                 "or wording changed that week - a definition change moves a rate as much as a "
                 "market does." % ("s" if len(sh) > 1 else "", "; ".join(parts), what))
    L.append("")


def _table(L, rows, cols, fmt):
    L.append("| " + " | ".join(cols) + " |")
    L.append("|" + "---|" * len(cols))
    for r in rows:
        L.append("| " + " | ".join(fmt(r)) + " |")
    L.append("")


def render(d):
    L = []
    A = L.append
    weeks = sorted({r["week"] for k in ("reliability", "thesis", "setups", "drift") for r in d[k]})
    A("# Scorecard — are the routines' calls holding up?")
    A("")
    A(J.provenance("derived re-read of `derived/{run-ledger,thesis-score,setup-journal,settle-drift}.csv` "
                   "and the narrative artifacts' word counts; no source file is modified",
                   "%d ISO week(s), %s → %s" % (len(weeks), weeks[0] if weeks else "—",
                                                weeks[-1] if weeks else "—"), "read-only"))
    A("")
    A("> **Read this before the tables.**")
    A(">")
    A("> 1. **Every rate carries its sample and its 95% interval** (Wilson). Two weeks whose")
    A(">    intervals overlap are not shown to differ - do not read a change between them.")
    A("> 2. **A week under %d rows is marked `thin`.** It is printed, never compared." % MIN_N)
    A("> 3. **These count outcomes of published calls; they do not grade the routines.** A HELD")
    A(">    rate is the share of published invalidation levels the next session did not breach -")
    A(">    a fact about the level, not advice, and not comparable across contracts.")
    A("> 4. **The selection biases of the source views carry through unchanged** - above all,")
    A(">    settle-drift only compares rows present in BOTH passes (see `derived/settle-drift.md`).")
    A("")

    A("## Fleet reliability — scheduled routine-days published on schedule")
    A("")
    _table(L, d["reliability"], ["Week", "Expected", "Published", "Rate", "95% interval"],
           lambda r: [r["week"], str(r["n"]), str(r["k"]), _pct(r["rate"]), _ci(r)])
    _shift_note(L, d["reliability"], "published rate")
    A("**What this shows.** Of the routine-days the schedule expected (holidays excluded, a routine")
    A("counted only after its first publication), the share this repo holds. It does **not** say")
    A("whether a run was on time - that is the run records' job, from 2026-12-28 - and a missing")
    A("artifact may be a run that fired and failed to push.")
    A("")

    A("## Thesis verdicts — the invalidation contract's HELD rate")
    A("")
    _table(L, d["thesis"], ["Week", "Briefs", "Judged", "HELD", "HELD rate", "95% interval", ""],
           lambda r: [r["week"], str(r["briefs"]), str(r["n"]), str(r["k"]), _pct(r["rate"]),
                      _ci(r), "thin" if r["thin"] else ""])
    _shift_note(L, d["thesis"], "HELD rate")
    A("**What this shows.** For each week's pre-market briefs, the share of judged names whose")
    A("published invalidation level held through the next session (UNJUDGED names are excluded,")
    A("not counted as breaks). It does **not** show whether holding was the brief's prediction -")
    A("an invalidation level is a risk line, so a low rate is not a 'wrong' brief. Read the trend")
    A("only where the intervals separate; the brief-count column says how many briefs scored at")
    A("all (`derived/thesis-score.md` lists the many that published no verdict table).")
    A("")

    A("## Setup journal — did the next session close up?")
    A("")
    _table(L, d["setups"], ["Week", "Scored setups", "Next close up", "Share up", "95% interval",
                            "Median next change %", ""],
           lambda r: [r["week"], str(r["n"]), str(r["k"]), _pct(r["rate"]), _ci(r),
                      "%+.2f" % r["median"], "thin" if r["thin"] else ""])
    _shift_note(L, d["setups"], "share up")
    A("**What this shows.** Of the Tier-A and Stalk setups the sweep published, the share whose")
    A("next session closed above the observation close. A coin would land near 50%; an interval")
    A("that contains 50% is a week with no evidence either way. It is a path count, not a result")
    A("to copy - see `derived/setup-journal.md` for the per-stylist split.")
    A("")

    A("## Settle drift — EU/UK rows that moved more than 1 pp after the 08:00 ET scan")
    A("")
    _table(L, d["drift"], ["Week", "Compared rows", "Moved > 1 pp", "Share", "95% interval",
                           "Faded or reversed", ""],
           lambda r: [r["week"], str(r["n"]), str(r["k"]), _pct(r["rate"]), _ci(r),
                      str(r["faded_or_reversed"]), "thin" if r["thin"] else ""])
    _shift_note(L, d["drift"], "drift share")
    A("**What this shows.** How often the morning EU/UK move a reader saw at 08:00 ET was more")
    A("than a point away by the 12:15 ET settle. It does **not** count the rows that faded out of")
    A("the settled table entirely (about 39% of morning rows over the archive), so it understates")
    A("fading - the share is a floor on how much the morning print can move, not an estimate.")
    A("")

    A("## Reading load — how much the fleet asks a reader to read per session")
    A("")
    _table(L, d["reading_load_weeks"], ["Week", "Sessions", "Median words / session",
                                        "≈ minutes at 250 wpm"],
           lambda r: [r["week"], str(r["sessions"]), "{:,}".format(r["median_words"]),
                      str(r["median_minutes"])])
    A("**What this shows.** The words of narrative markdown the routines published per trading")
    A("session (skip markers, `_`-prefixed scratch files and `derived/` excluded). It is the")
    A("measure for the ARTIFACT LAYOUT rule added to the fleet's shared instructions on")
    A("2026-12-27 - an at-a-glance block, eight-column tables, a sentence said once. If that rule")
    A("works, this number falls from the week of 2026-12-28; if it does not, it is the evidence.")
    A("It says nothing about whether the words are useful - only how many there are.")
    A("")
    A("## Method and caveats")
    A("")
    A("| Field | Value |")
    A("|---|---|")
    A("| Interval | Wilson score, z = %.2f |" % Z)
    A("| Thin week | fewer than %d rows |" % MIN_N)
    A("| Week | ISO week of the session the row belongs to (brief date, publication date, settle date) |")
    A("| Reading load | `str.split()` word count of every dated `.md` in the narrative families |")
    A("")
    return "\n".join(L) + "\n"


def main(argv):
    data = build()
    if "--check" in argv:
        print("scorecard: %d reliability weeks, %d thesis weeks, %d setup weeks, %d drift weeks"
              % (len(data["reliability"]), len(data["thesis"]), len(data["setups"]), len(data["drift"])))
        return 0
    a = J.write_if_changed(os.path.join(J.REPO, OUT_ROOT, "scorecard.md"), render(data))
    b = J.write_json(os.path.join(J.REPO, OUT_ROOT, "scorecard.json"), data)
    print("scorecard.md %s · scorecard.json %s" % (a, b))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
