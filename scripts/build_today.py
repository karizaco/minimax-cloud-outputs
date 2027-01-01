#!/usr/bin/env python3
"""Today - the one page to open first. A two-minute read of a ~40-file session.

Why: a trading day publishes ~40 narrative files (2026-12-23: ~151,000 words, about ten
hours of reading) and nothing tells a reader which three to open. This page is a JOIN,
not a summary: it restates nothing in its own words, it copies the fleet's own claims
side by side, and it links to the file that holds each one.

  1. the fleet strip   - every scheduled slot: OK / DEGRADED n / LATE / SKIPPED / MISSING
  2. the names         - the names the most pre-market routines saw, with the move each
                         routine published, the settled move and the first catalyst text
  3. what changed      - the Tier-A and Focus boards against the previous board: new,
                         dropped, still on
  4. exceptions        - the count and the top items from `exceptions.md`
  5. where to read     - the artifacts in reading order

`derived/<date>/today.md` per session, and `derived/today.md` - the latest trading
session - as a stable link.

  python3 scripts/build_today.py              # every session, and derived/today.md
  python3 scripts/build_today.py 2026-12-24   # one session
  python3 scripts/build_today.py --check
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joinlib as J  # noqa: E402
import _fleetview as F  # noqa: E402
import build_exceptions as BX  # noqa: E402

OUT_ROOT = "derived"
TOP_NAMES = 10

READING_ORDER = (
    ("Before the open", ("26-agentic-pre-market-brief", "25-ntrt-gap-brief-daily",
                         "08-stock-screener-pre-market-gapper", "15-earnings-reaction-scanner",
                         "02-asia-pre-market-reactions")),
    ("After the open", ("17-us-stocks-in-play-open", "26b-agentic-pre-market-brief-refresh-0920",
                        "12-cross-asset-correlation-snapshot", "15b-earnings-reaction-settlement")),
    ("Into the close", ("17-us-stocks-in-play", "04-reversal-bullish-3:55",
                        "10-stock-screener-breadth-snapshot")),
    ("After the close", ("23-agentic-post-market-brief", "09-stock-screener-daily-sweep-18:30",
                         "16-unusual-options-flow-daily", "05-eod-international-daily",
                         "17b-us-stocks-in-play-settlement")),
)


def _board(date, name):
    return set(J.tickers_from(F.csv_rows("daily-screens/%s/%s.csv" % (date, name))))


def previous_board_date(date):
    dates = [d for d in J.dated_dirs("daily-screens") if d < date
             and (os.path.exists(os.path.join(J.REPO, "daily-screens", d, "tier-a.csv"))
                  or os.path.exists(os.path.join(J.REPO, "daily-screens", d, "focus.csv")))]
    return dates[-1] if dates else None


def board_diff(date):
    prev = previous_board_date(date)
    out = {"previous": prev, "boards": {}}
    for name in ("tier-a", "focus"):
        now = _board(date, name)
        before = _board(prev, name) if prev else set()
        if not now and not before:
            continue
        out["boards"][name] = {"new": sorted(now - before), "dropped": sorted(before - now),
                               "still": sorted(now & before), "size": len(now)}
    return out


def top_names(date, views):
    led = {r["ticker"].upper(): r for r in F.ledger_rows(date)}
    rows = []
    for r in F.csv_rows("derived/%s/confirmation.csv" % date):
        t = (r.get("ticker") or "").upper()
        try:
            n = int(r.get("n_families") or 0)
        except ValueError:
            n = 0
        if n < 2:
            continue
        lr = led.get(t, {})
        fams = views.get(t, {})
        cat = None
        for src in (lr.get("catalyst"), lr.get("in_play_catalyst")):
            cat = cat or BX._catalyst_text(src)
        for fam in ("NTRT #25", "pre-open #92a", "brief #26", "earnings #15"):
            if not cat and fam in fams:
                cat = fams[fam]["catalyst"]
        gaps = [v["gap"] for v in fams.values() if v["gap"] is not None]
        pm = lr.get("pre_mkt_pct")
        if pm is None and gaps:
            pm = sorted(gaps)[len(gaps) // 2]
        rows.append({"ticker": t, "n": n, "families": (r.get("families") or "").replace("|", ", "),
                     "pre_mkt_pct": pm, "settled_pct": lr.get("settled_change_pct"),
                     "catalyst": cat})
    rows.sort(key=lambda x: (-x["n"], -abs(x["pre_mkt_pct"] or 0), x["ticker"]))
    return rows[:TOP_NAMES]


def _pct(v):
    return "—" if v is None else "%+.2f" % v


def newest_pushed(date):
    """The newest artifact this board actually READ, as ET wall clock.

    WHY (2027-01-01): the board's stamp was the build DATE, so a board rebuilt at 12:45 ET
    and a board rebuilt at 23:00 ET on the same day carried the SAME stamp, and a reader
    opening it at 15:00 could not tell which one they were looking at. The board now says
    what it COVERS. (The rebuild cadence itself is a GitHub Actions cron, and neither
    credential this fleet holds can write .github/workflows/ - so the cadence stays as it
    is and the board states its own coverage instead.)"""
    import glob
    import json
    best = None
    for path in glob.glob(os.path.join(J.REPO, "runs", "*", "%s__*.json" % date)):
        try:
            with open(path, encoding="utf-8") as fh:
                rec = json.load(fh)
        except (OSError, ValueError):
            continue
        t = rec.get("pushed_at_et") or rec.get("first_pushed_at_et")
        if t and (best is None or str(t) > str(best)):
            best = t
    return best


def render(date, status, names, diff, ex, now):
    L = []
    A = L.append
    trading = F.is_trading_day(date)
    pub = [r for r in status if r["state"] == "published"]
    deg = [r for r in pub if r["scan"] == "degraded"]
    late = [r for r in status if r.get("run_status") == "late"]
    miss = [r for r in status if r["state"] == "missing"]
    skip = [r for r in status if r["state"] == "skipped"]
    pending = [r for r in status if r["state"] == "not_yet"]
    expected = [r for r in status if r["state"] not in ("not_scheduled",)]

    A("# Today — %s" % date)
    A("")
    A(J.provenance("derived join of the session's artifacts, the skip markers, the run records, "
                   "`derived/%s/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file "
                   "is modified" % date,
                   "session %s · %d scheduled slot(s)" % (date, len(expected)),
                   "read-only · content through %s"
                   % (newest_pushed(date) or "the last run record")))
    A("")
    if not trading:
        A("**No US session on %s.** The weekday routines declined with markers; the strip below "
          "shows the weekend routines and the skips." % date)
    else:
        lead = ("**%d of %d scheduled slots published**" % (len(pub), len(expected)))
        bits = []
        if deg:
            bits.append("%d with degraded sources" % len(deg))
        if late:
            bits.append("%d late" % len(late))
        if skip:
            bits.append("%d declined with a marker" % len(skip))
        if miss:
            bits.append("**%d missing**" % len(miss))
        if pending:
            bits.append("%d not due yet" % len(pending))
        A(lead + (" — " + ", ".join(bits) if bits else "") + ".")
        if names:
            A("The names the most pre-market routines saw: %s."
              % ", ".join("**%s** (%d)" % (n["ticker"], n["n"]) for n in names[:5]))
        if ex["count"]:
            A("%d exception(s) need a look - see `derived/%s/exceptions.md`." % (ex["count"], date))
    A("")
    A("> Every value below is copied from the artifact named beside it. A blank is *not")
    A("> measured*, never zero. Nothing here is a direction, a size or a recommendation.")
    A("")

    A("## Fleet")
    A("")
    A("| Slot (ET) | Routine | State | Note |")
    A("|---|---|---|---|")
    for r in status:
        note = r.get("caveat") or r.get("reason") or ""
        note = note.replace("|", "/")
        if len(note) > 90:
            note = note[:87].rstrip() + "..."
        word = F.state_word(r)
        if r["state"] == "not_scheduled" and "not started" not in word and "had not started" in (r.get("reason") or ""):
            word = "not started"
        A("| %s | %s | %s | %s |" % (r["slot"], r["label"], word, note))
    A("")
    A("**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -")
    A("open its source-health section before trusting a number from it. `status disagrees`")
    A("means the artifact's banner and its front matter claim different states. `MISSING`")
    A("means no artifact and no skip marker: the repo cannot tell a failed run from one that")
    A("never fired. `LATE` comes from the run records, which start with the 2026-12-27 push")
    A("helper - before that, lateness is only in the artifacts' prose.")
    A("")

    if trading:
        A("## Names on the most routines")
        A("")
        if names:
            A("| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |")
            A("|---|---|---|---|---|---|")
            for n in names:
                cat = (n["catalyst"] or "—").replace("|", "/")
                if len(cat) > 80:
                    cat = cat[:77].rstrip() + "..."
                A("| %s | %d | %s | %s | %s | %s |" % (n["ticker"], n["n"], n["families"],
                  _pct(n["pre_mkt_pct"]), _pct(n["settled_pct"]), cat))
            A("")
            A("**What this shows.** How many of the pre-market routines (screen, gap brief, flow,")
            A("reminders, reactions) published each name - a name on several of them persisted")
            A("across their different clocks. It is a count of *corroboration*, not of quality.")
            A("The settled move is `us-eod`'s; a blank means the close was not in the EOD file.")
            A("Full table: `derived/%s/confirmation.md`." % date)
        else:
            A("No name was published by two or more pre-market routines (or the confirmation")
            A("view has not been built for this session).")
        A("")

        A("## What changed since the previous board")
        A("")
        if diff["boards"]:
            A("Compared with the boards of **%s**." % (diff["previous"] or "— (no earlier board)"))
            A("")
            A("| Board | Size | New | Dropped | Still on |")
            A("|---|---|---|---|---|")
            for name, b in diff["boards"].items():
                def few(xs):
                    return ("%d: %s" % (len(xs), ", ".join(xs[:8]) + (" ..." if len(xs) > 8 else ""))) if xs else "0"
                A("| %s | %d | %s | %s | %s |" % (name, b["size"], few(b["new"]),
                                                  few(b["dropped"]), few(b["still"])))
            A("")
            A("**What this shows.** The day-over-day diff of the sweep's own boards. A name *still")
            A("on* has survived another screen; a *new* name has one day of history. Streaks over")
            A("more than two boards are in `derived/persistence.md`.")
        else:
            A("No Tier-A or Focus board was published for this session.")
        A("")

    A("## Exceptions")
    A("")
    fl = ex["fleet"]
    items = []
    for r in fl["missing"]:
        items.append("**%s** (%s) is missing - no artifact and no marker." % (r["label"], r["slot"]))
    for r in fl["skip_contradicts_calendar"]:
        items.append("**%s** skipped a trading day saying \"%s\"." % (r["label"], r["reason"][:70]))
    for r in fl["disagrees"][:3]:
        items.append("**%s**: the banner and the front matter disagree about its status." % r["label"])
    for r in ex["not_looked_up"][:3]:
        items.append("**%s** moved %+.1f%% pre-market and the earnings scanner did not look it up."
                     % (r["ticker"], r["pre_mkt_pct"]))
    for r in ex["unexplained_movers"][:3]:
        items.append("**%s** settled %+.1f%% and no routine published a catalyst." % (r["ticker"], r["change_pct"]))
    flips = [r for r in ex["gap_conflicts"] if r["sign_flip"]]
    if flips:
        items.append("%d name(s) carry opposite-signed pre-market moves in different routines (%s)."
                     % (len(flips), ", ".join(r["ticker"] for r in flips[:5])))
    if items:
        for it in items[:10]:
            A("- " + it)
    else:
        A("Nothing outside the routine today.")
    A("")
    A("Full list, with every conflict between routines: `derived/%s/exceptions.md`." % date)
    A("")

    A("## Where to read more")
    A("")
    by_routine = {r["routine"]: r for r in status}
    for phase, routines in READING_ORDER:
        links = []
        for rt in routines:
            r = by_routine.get(rt)
            if r and r.get("artifact"):
                links.append("%s `%s`" % (r["label"], r["artifact"]))
        if links:
            A("- **%s:** %s" % (phase, "; ".join(links)))
    A("- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), "
      "`derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` "
      "(the same, interactive).")
    A("")
    return "\n".join(L) + "\n"


def build_one(date, now, records):
    status = F.fleet_status(date, now=now, records=records)
    views = BX.premarket_views(date) if F.is_trading_day(date) else {}
    names = top_names(date, views) if views else []
    diff = board_diff(date) if F.is_trading_day(date) else {"previous": None, "boards": {}}
    ex = BX.build_one(date, records=records)
    return render(date, status, names, diff, ex, now)


def latest_session(now):
    today = now.date().isoformat()
    sessions = [d for d in F.session_dates() if d <= today and F.is_trading_day(d)]
    return sessions[-1] if sessions else None


def main(argv):
    check = "--check" in argv
    now = F.et_now()
    records = F.load_records()
    dates = [a for a in argv[1:] if J.DATE_RE.match(a)]
    if not dates:
        dates = [d for d in F.session_dates()
                 if os.path.exists(os.path.join(J.REPO, "derived", d, "ledger.jsonl"))]
    latest = latest_session(now)
    written = 0
    for d in dates:
        text = build_one(d, now, records)
        if check:
            continue
        if J.write_if_changed(os.path.join(J.REPO, OUT_ROOT, d, "today.md"), text) == "written":
            written += 1
        if d == latest:
            J.write_if_changed(os.path.join(J.REPO, OUT_ROOT, "today.md"), text)
    if latest and latest not in dates and not check:
        J.write_if_changed(os.path.join(J.REPO, OUT_ROOT, "today.md"), build_one(latest, now, records))
    print("today: %d session(s), %d written, latest %s%s" % (len(dates), written, latest,
                                                           " (check only)" if check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
