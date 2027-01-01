#!/usr/bin/env python3
"""Source health - which DATA SOURCE is failing, how often, and for how long.

Why: every artifact publishes a `degraded_sources:` count and names the source in its
Source-health section. Nobody rolls those up. The Cboe delayed-quote CDN answered 403 on
the breadth snapshot essentially every day in December 2026, and every routine that
tried it published a standing `DEGRADED 1` and fell back to Yahoo - a permanent tax,
paid silently, on every fire, with no view that says so.

This builder reads the published artifacts and counts the FAILURE MENTIONS per source per
session day, then ranks the sources by how long they have been failing:

  * days failed   - distinct session days whose artifacts mention the source failing
  * streak        - consecutive session days, counting back from the newest
  * routines      - which artifact families keep hitting it
  * mode          - the failure that is named most often (403 / 429 / timeout / ...)
  * verdict       - RETIRE (a source that fails every day and is always worked around),
                    FIX (it still carries data nobody else has), or WATCH

It computes NOTHING new: every row is a mention copied out of a published artifact, and
the artifact path is printed beside it so a reader can check the claim.

  python3 scripts/build_source_health.py            # build derived/source-health.{md,csv}
  python3 scripts/build_source_health.py --check    # report, write nothing
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joinlib as J  # noqa: E402

OUT_ROOT = "derived"
LOOKBACK_DAYS = 30

# the artifact families the fleet publishes narrative markdown into
FAMILIES = ("daily-briefs", "daily-screens", "earnings", "us-stocks-in-play", "ntrt",
            "preopen-feed", "options-flow", "cross-asset", "asia-pre-market",
            "international-eod", "macro-calendar", "weekly", "daily-digest", "catalog")

# canonical source name -> the tokens that mean it in the prose
SOURCES = (
    ("Cboe delayed-quote CDN", r"\bCboe\b|\bCBOE\b"),
    ("Nasdaq", r"\bNasdaq\b"),
    ("Yahoo", r"\bYahoo\b"),
    ("TradingView scanner", r"\bTradingView\b"),
    ("shibui", r"\bshibui\b"),
    ("StockTwits", r"\bStockTwits\b"),
    ("Finviz", r"\bFinviz\b"),
    ("MarketBeat", r"\bMarketBeat\b"),
    ("Stooq", r"\bStooq\b"),
    ("FRED", r"\bFRED\b"),
    ("BLS / DOL release", r"\bBLS\b|\bDOL\b|Department of Labor"),
    ("Alpha Vantage", r"\bAlpha Vantage\b"),
    ("Polygon", r"\bPolygon\b"),
    ("MCP bridge", r"\bMCP bridge\b|\bmcp_bridge\b"),
    ("xAI live search", r"\bxAI\b|\bGrok\b"),
    ("SEC / EDGAR", r"\bEDGAR\b|\bSEC\b"),
)

# A failure, not a success, and not ordinary prose. "closed" and "stale" were tried and
# dropped: "the session closed" and "the STALE 08:30 brief" are not source failures, and they
# named half the fleet. A failure must ALSO sit close to the source it is about.
FAILURE = re.compile(
    r"(?<![\d.,])(403|404|429|502|503|5xx)(?![\d.,%])"
    r"|forbidden|timed? ?out|timeout|blocked|refused|"
    r"unavailable|unreachable|not reachable|did not answer|no answer|could not be reached|"
    r"rate.?limit|failed|fails|error|rejected|denied",
    re.I)
NEAR = 45           # "the Cboe CDN 403" - the failure follows the source this closely
NEAR_BEFORE = 25     # "403 from the Cboe CDN" - the failure may also come first
NEGATED = re.compile(r"\b(not|no|never|without|zero)\b", re.I)   # "not a screener error"

VERDICT_FIX = "FIX"
VERDICT_RETIRE = "RETIRE"
VERDICT_WATCH = "WATCH"


def iso_dates():
    """Every session date that has narrative artifacts, newest first."""
    seen = []
    for fam in FAMILIES:
        d = os.path.join(J.REPO, fam)
        if not os.path.isdir(d):
            continue
        for root, _dirs, files in os.walk(d):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                rel = os.path.relpath(os.path.join(root, fn), J.REPO)
                m = re.search(r"(\d{4}-\d{2}-\d{2})", rel)
                if m:
                    seen.append(m.group(1))
    return sorted(set(seen), reverse=True)


def artifacts_for(date):
    """Every narrative markdown whose path carries this date."""
    out = []
    for fam in FAMILIES:
        d = os.path.join(J.REPO, fam)
        if not os.path.isdir(d):
            continue
        for root, _dirs, files in os.walk(d):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                path = os.path.join(root, fn)
                rel = os.path.relpath(path, J.REPO)
                if date in rel:
                    out.append(rel)
    return sorted(out)


def mentions(text):
    """[(source, mode, line)] for the failure lines in one artifact."""
    out = []
    for line in text.splitlines():
        line = line.strip()
        if not line or not FAILURE.search(line):
            continue
        if line.startswith("|"):
            # A TABLE ROW IS DATA, NOT PROSE. Measured 2027-01-01: "3,403%" inside a
            # share-price table was read as an HTTP 403, and "Block Inc" read as
            # "blocked" - a source-health view that mines tables is a view of the
            # numbers, not of the sources. Failures are published in PROSE.
            continue
        for name, pat in SOURCES:
            src = re.search(pat, line, re.I)
            if not src:
                continue
            # the failure must be ABOUT this source, not 120 characters away from it
            mode = None
            for fm in FAILURE.finditer(line):
                after = fm.start() - src.start()
                if not (0 <= after <= NEAR or -NEAR_BEFORE <= after < 0):
                    continue
                # "not a screener error", "no error recorded" - a failure that is
                # denied in the same breath is not a failure of that source.
                lead = line[max(0, fm.start() - 30):fm.start()]
                if NEGATED.search(lead):
                    continue
                mode = fm.group(0).strip().lower() or "failed"
                break
            if mode is None:
                continue
            out.append((name, mode, line[:240]))
            break          # one source per line: the first match wins
    return out


def collect():
    """{date: {source: {"modes": Counter, "artifacts": set}}}"""
    per_day = {}
    for date in iso_dates():
        by_src = {}
        for rel in artifacts_for(date):
            try:
                with open(os.path.join(J.REPO, rel), encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            seen_here = set()
            for name, mode, _line in mentions(text):
                if name in seen_here:
                    continue          # one artifact says it once
                seen_here.add(name)
                rec = by_src.setdefault(name, {"modes": {}, "artifacts": set()})
                rec["modes"][mode] = rec["modes"].get(mode, 0) + 1
                rec["artifacts"].add(rel)
        if by_src:
            per_day[date] = by_src
    return per_day


def streak_of(dates, source):
    """Consecutive session days, counting back from the newest, that mention the source."""
    n = 0
    for d in dates:
        if source in per_day.get(d, {}):
            n += 1
        else:
            break
    return n


def render(data, dates):
    rows = []
    for source in sorted({s for d in per_day.values() for s in d}):
        failed_days = [d for d in dates if source in per_day.get(d, {})]
        if not failed_days:
            continue
        modes = {}
        arts = {}
        for d in failed_days:
            rec = per_day[d][source]
            for m, c in rec["modes"].items():
                modes[m] = modes.get(m, 0) + c
            for a in rec["artifacts"]:
                arts[a] = arts.get(a, 0) + 1
        streak = streak_of(dates, source)
        top_mode = max(modes.items(), key=lambda kv: (kv[1], kv[0]))[0] if modes else "failed"
        top_arts = sorted(arts.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        if len(failed_days) >= max(5, 0.75 * len(dates)):
            verdict = VERDICT_RETIRE
        elif streak >= 5:
            verdict = VERDICT_FIX
        else:
            verdict = VERDICT_WATCH
        rows.append({
            "source": source,
            "days_failed": len(failed_days),
            "sessions": len(dates),
            "streak": streak,
            "top_mode": top_mode,
            "mentions": sum(modes.values()),
            "artifacts": len(arts),
            "verdict": verdict,
            "last_failed": failed_days[0],
            "first_failed": failed_days[-1],
            "top_artifacts": "; ".join("%s (%d)" % (a, c) for a, c in top_arts),
        })
    rows.sort(key=lambda r: (-r["days_failed"], -r["streak"], r["source"]))

    L = []
    A = L.append
    A("# Source health - which data source is failing, and for how long")
    A("")
    A(J.provenance("a read of every narrative artifact in the last %d sessions" % len(dates),
                   "the failure mentions published in the artifacts' own Source-health sections",
                   "a mention is a mention, not a probe: the source may work now"))
    A("")
    A("**%d source(s) were named as failing in at least one session.**" % len(rows))
    A("")
    A("| source | days failed | streak | mode | verdict | last seen |")
    A("|---|---|---|---|---|---|")
    for r in rows:
        A("| %s | %d/%d | %d | %s | **%s** | %s |"
          % (r["source"], r["days_failed"], r["sessions"], r["streak"], r["top_mode"],
             r["verdict"], r["last_failed"]))
    A("")
    A("**How to read it.** `days failed` counts the SESSIONS whose artifacts name the source as")
    A("failing - a routine that tries it twice in a day still counts once. `streak` counts the")
    A("consecutive sessions, counting back from the newest. **RETIRE** means the source failed in")
    A("at least 75% of the sessions looked at: every routine that calls it pays a permanent")
    A("degraded-source tax, and the honest fix is to stop calling it and publish the fallback")
    A("alone. **FIX** means it failed on five consecutive sessions - it still carries data nobody")
    A("else has, so the egress path is worth repairing rather than removing.")
    A("")
    A("**This view mines PROSE.** A failure published only in a table, or only in a routine's")
    A("private notes, is not counted - so these are lower bounds, and a source with no row here")
    A("is not a source that worked.") 
    A("")
    A("## Where each one failed")
    A("")
    for r in rows:
        A("### %s - %s" % (r["source"], r["verdict"]))
        A("")
        A("- sessions: %d of the last %d (streak %d, last on %s, first on %s)"
          % (r["days_failed"], r["sessions"], r["streak"], r["last_failed"], r["first_failed"]))
        A("- the failure named most often: **%s** (%d mention(s))" % (r["top_mode"], r["mentions"]))
        A("- artifacts that named it: %s" % (r["top_artifacts"] or "-"))
        A("")
    A("## Full mention list")
    A("")
    A("| date | source | mode | artifact |")
    A("|---|---|---|---|")
    for date in dates:
        for source, rec in sorted(per_day.get(date, {}).items()):
            for mode, c in sorted(rec["modes"].items()):
                for art in sorted(rec["artifacts"])[:1]:
                    A("| %s | %s | %s | `%s` |" % (date, source, mode, art))
    A("")
    return "\n".join(L) + "\n", rows


per_day = {}
dates = []


def write_csv(path, rows):
    """A real CSV: the machine view of the same rows."""
    fields = ["source", "days_failed", "sessions", "streak", "top_mode", "mentions",
              "artifacts", "verdict", "last_failed", "first_failed", "top_artifacts"]
    out = []
    for r in rows:
        out.append(",".join('"%s"' % str(r.get(f, "")).replace('"', '""') for f in fields))
    text = ",".join(fields) + "\n" + ("\n".join(out) + "\n" if out else "")
    return J.write_if_changed(path, text)


def main(argv):
    global per_day, dates
    check_only = "--check" in argv
    dates = iso_dates()[:LOOKBACK_DAYS]
    per_day = collect()
    text, rows = render(per_day, dates)
    md = os.path.join(J.REPO, OUT_ROOT, "source-health.md")
    csv_path = os.path.join(J.REPO, OUT_ROOT, "source-health.csv")
    if check_only:
        cur = open(md, encoding="utf-8").read() if os.path.exists(md) else ""
        return 0 if cur == text else 1
    a = J.write_if_changed(md, text)
    b = J.write_json(csv_path.replace(".csv", ".json"), rows)
    c = write_csv(csv_path, rows)
    print("source-health: %s, %s, %s (%d sources)" % (a, b, c, len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))