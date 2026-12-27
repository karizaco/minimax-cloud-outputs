#!/usr/bin/env python3
"""The fleet, read the same way by every human-facing view.

The Today page, the exceptions list and the dashboard all need the same three answers
for a session: which routines published, in what state each artifact SAYS it is, and
which routines declined on purpose. Before this module each view would have parsed the
scan line, the front matter and the skip markers its own way - which is exactly how the
fleet's artifacts came to describe their own status three different ways. One reader.

Nothing here writes. Every value is read from a named file, and an unreadable value is
None, never a guess.

  state      published | skipped | missing | not_yet | not_scheduled
  scan       ok | degraded | skipped | failed | None   (the artifact's scan line)
  consistent False when the scan line and the front matter / body Status disagree
"""
import datetime
import fnmatch
import glob
import json
import os
import re

import _joinlib as J
import build_run_ledger as RL

SCAN_RE = re.compile(r"^\*\*(OK|DEGRADED\s+(\d+)|SKIPPED|FAILED)\b(.*?)\*\*\s*$")
BODY_STATUS_RE = re.compile(r"^-\s*Status:\s*`([A-Za-z_]+)`", re.M)
MARKER_NN_RE = re.compile(r"Cron\s*#\s*([0-9]{2}[a-z]?)", re.I)
MARKER_REASON_RE = re.compile(r"^\s*-\s*\*{0,2}Reason:?\*{0,2}:?\s*(.+)$", re.M | re.I)

# The routines whose artifacts are NOT one-per-session narratives, so a status read is
# not meaningful (a CSV snapshot, a weekly ISO-week file).
NO_SCAN = {"20-eod-watchlist-csv-snapshot"}

# Human labels for the slots, shorter than the routine ids.
LABELS = {
    "01-weekly-mcp-health-check": "MCP health (weekly)",
    "19-earnings-reminder-daily": "Earnings reminders",
    "02-asia-pre-market-reactions": "Asia pre-market",
    "15-earnings-reaction-scanner": "Earnings reactions",
    "26-agentic-pre-market-brief": "Pre-market brief",
    "92a-preopen-catalyst-capture-0830": "Pre-open feed 08:30",
    "08-stock-screener-pre-market-gapper": "Pre-market gapper",
    "25-ntrt-gap-brief-daily": "NTRT gap brief",
    "26b-agentic-pre-market-brief-refresh-0920": "Brief refresh 09:20",
    "07-stock-screener-focus-rvol-09:45": "Focus RVOL",
    "17-us-stocks-in-play-open": "Stocks in play (open)",
    "92b-preopen-catalyst-capture-0950": "Pre-open feed 09:50",
    "12-cross-asset-correlation-snapshot": "Cross-asset",
    "15b-earnings-reaction-settlement": "EU/UK settlement",
    "10-stock-screener-breadth-snapshot": "Breadth",
    "13-macro-calendar-midweek": "Macro midweek",
    "06-stock-screener-pattern-study-backlog": "Pattern study (Sat)",
    "14-macro-calendar-week-ahead": "Macro week ahead (Sun)",
    "04-reversal-bullish-3:55": "Reversal bullish",
    "17-us-stocks-in-play": "Stocks in play (pre-close)",
    "20-eod-watchlist-csv-snapshot": "US EOD snapshot",
    "15c-earnings-reaction-bell": "Earnings bell read",
    "04b-reversal-bullish-settled": "Reversal settled",
    "05-eod-international-daily": "International EOD",
    "16-unusual-options-flow-daily": "Options flow",
    "17b-us-stocks-in-play-settlement": "Stocks in play (settled)",
    "22-weekly-market-recap-preview": "Weekly preview (Sun)",
    "09-stock-screener-daily-sweep-18:30": "Daily sweep",
    "23-agentic-post-market-brief": "Post-market brief",
}


def nn_of(routine):
    return routine.split("-", 1)[0]


def label(routine):
    return LABELS.get(routine, routine)


def et_now():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/New_York"))
    except Exception:
        return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))


def read_text(path, limit=None):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read(limit) if limit else fh.read()
    except OSError:
        return None


def front_matter(text):
    """`key: value` pairs of a leading YAML block. Flat keys only; quotes stripped."""
    out = {}
    if not text or not text.startswith("---"):
        return out
    lines = text.split("\n")
    for line in lines[1:200]:
        if line.strip() == "---":
            break
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return out


def scan_line(text):
    """(state, n, caveat) from the artifact's scan line, or (None, None, None)."""
    if not text:
        return None, None, None
    for line in text.split("\n")[:60]:
        m = SCAN_RE.match(line.strip())
        if m:
            word = m.group(1).split()[0].lower()
            n = int(m.group(2)) if m.group(2) else (0 if word == "ok" else None)
            rest = m.group(3).strip()
            rest = rest.lstrip("·-").strip()
            return word, n, rest or None
    return None, None, None


def status_claims(path):
    """What an artifact says about itself: scan line, front matter, body Status."""
    text = read_text(path, 200000)
    scan, n, caveat = scan_line(text)
    fm = front_matter(text)
    body = None
    if text:
        m = BODY_STATUS_RE.search(text)
        body = m.group(1).lower() if m else None
    fm_status = (fm.get("status") or "").lower() or None
    deg = fm.get("degraded_sources")
    try:
        deg = int(deg) if deg not in (None, "") else None
    except ValueError:
        deg = None
    consistent = True
    claimed = [s for s in (fm_status, body) if s]
    if scan == "degraded" and any(s == "ok" for s in claimed):
        consistent = False
    if scan == "ok" and any(s == "degraded" for s in claimed):
        consistent = False
    if scan == "degraded" and n is not None and deg is not None and n != deg:
        consistent = False
    if scan == "ok" and deg:
        consistent = False
    return {
        "scan": scan, "scan_n": n, "caveat": caveat, "fm_status": fm_status,
        "body_status": body, "degraded_sources": deg, "consistent": consistent,
        "run_status": (fm.get("run_status") or "").lower() or None,
    }


def skip_markers(date):
    """{nn: reason} for every deliberate skip recorded for this date."""
    out = {}
    for path in sorted(glob.glob(os.path.join(J.REPO, "refs", "skipped-markers", date + "_SKIPPED_*.md"))):
        text = read_text(path, 4000) or ""
        m = MARKER_NN_RE.search(text)
        nn = m.group(1) if m else None
        base = os.path.basename(path)
        if nn is None and "-0830" in base:
            nn = "92a"
        elif nn is None and "-0950" in base:
            nn = "92b"
        if nn == "92":
            nn = "92a" if "0830" in base else ("92b" if "0950" in base else "92")
        r = MARKER_REASON_RE.search(text)
        key = nn
        if nn == "17":
            key = "17-open" if "open" in base else ("17b" if "settled" in base else "17")
        out[key] = (r.group(1).strip() if r else "skipped (no reason recorded)")[:220]
    for path in sorted(glob.glob(os.path.join(J.REPO, "preopen-feed", date + "-*.SKIPPED.md"))):
        text = read_text(path, 4000) or ""
        r = MARKER_REASON_RE.search(text)
        key = "92a" if "-0830" in path else "92b"
        out.setdefault(key, (r.group(1).strip() if r else "skipped")[:220])
    return out


def marker_key(routine):
    nn = nn_of(routine)
    if routine == "17-us-stocks-in-play-open":
        return "17-open"
    return nn


def load_records():
    recs, _bad = RL.load_run_records()
    return recs


def expected_on(routine, days, date):
    d = datetime.date.fromisoformat(date)
    wd = d.weekday()
    if days == "Mon-Fri":
        return wd < 5
    if days == "every day":
        return True
    return RL.WEEKDAY.get(days) == wd


def artifact_for(pattern, date):
    """The routine's artifact for this date, or None. ISO-week files map to their week."""
    if "2026-W*" in pattern:
        y, w, _ = datetime.date.fromisoformat(date).isocalendar()
        p = os.path.join(J.REPO, pattern.replace("2026-W*", "%d-W%02d" % (y, w)))
        return os.path.relpath(p, J.REPO).replace(os.sep, "/") if os.path.exists(p) else None
    for path in sorted(glob.glob(os.path.join(J.REPO, pattern))):
        rel = os.path.relpath(path, J.REPO).replace(os.sep, "/")
        if date in rel:
            return rel
    return None


_ONSET = {}


def onset(routine, pattern):
    """The first date this repo holds an artifact for the routine (None if never).
    A day before it is not a miss - the routine did not exist yet (#15c: 2026-12-24)."""
    key = (J.REPO, routine)        # keyed by the repo root: tests point J.REPO elsewhere
    if key not in _ONSET:
        dates = []
        for path in glob.glob(os.path.join(J.REPO, pattern)):
            m = re.search(r"(20\d{2}-\d{2}-\d{2})", path.replace(os.sep, "/"))
            if m:
                dates.append(m.group(1))
            else:
                w = re.search(r"(20\d{2})-W(\d{2})", path)
                if w:
                    dates.append(datetime.date.fromisocalendar(int(w.group(1)), int(w.group(2)), 7).isoformat())
        _ONSET[key] = min(dates) if dates else None
    return _ONSET[key]


def is_trading_day(date):
    """A session the fleet treated as open: the EOD file exists, or most weekday
    routines published (the EOD file lands after 16:00, so a same-day build cannot
    wait for it), and it is a weekday."""
    if datetime.date.fromisoformat(date).weekday() >= 5:
        return False
    if os.path.exists(os.path.join(J.REPO, "us-eod", date + ".csv")):
        return True
    hits = 0
    for routine, _fire, days, pattern, _c in RL.SCHEDULE:
        if days == "Mon-Fri" and artifact_for(pattern, date):
            hits += 1
    return hits >= 4


def fleet_status(date, now=None, records=None):
    """One row per routine scheduled on this date's weekday, in slot order."""
    now = now or et_now()
    records = load_records() if records is None else records
    markers = skip_markers(date)
    trading = is_trading_day(date)
    rows = []
    for routine, fire, days, pattern, _cadence in RL.SCHEDULE:
        if not expected_on(routine, days, date):
            continue
        weekday_routine = days in ("Mon-Fri", "Wed")
        art = artifact_for(pattern, date)
        row = {"routine": routine, "label": label(routine), "nn": nn_of(routine),
               "slot": fire, "days": days, "artifact": art, "state": None,
               "scan": None, "scan_n": None, "caveat": None, "consistent": None,
               "run_status": None, "lag_min": None, "reason": None}
        if art:
            row["state"] = "published"
            if routine not in NO_SCAN and art.endswith(".md"):
                c = status_claims(os.path.join(J.REPO, art))
                row.update({"scan": c["scan"], "scan_n": c["scan_n"], "caveat": c["caveat"],
                            "consistent": c["consistent"], "run_status": c["run_status"]})
            rec = RL.record_for(records, pattern, date)
            if rec:
                row["run_status"] = rec.get("run_status") or row["run_status"]
                row["lag_min"] = rec.get("delivery_lag_min")
                if rec.get("status_consistent") is False:
                    row["consistent"] = False
        elif marker_key(routine) in markers:
            row["state"] = "skipped"
            row["reason"] = markers[marker_key(routine)]
        elif weekday_routine and not trading:
            row["state"] = "not_scheduled"
            row["reason"] = "no session (holiday)"
        elif onset(routine, pattern) is None or date < onset(routine, pattern):
            row["state"] = "not_scheduled"
            row["reason"] = "the routine had not started publishing yet"
        else:
            hh, mm = (int(x) for x in fire.split(":"))
            due = datetime.datetime.combine(datetime.date.fromisoformat(date),
                                            datetime.time(hh, mm), tzinfo=now.tzinfo)
            # Three hours of grace: a late fire is still possible, and a same-day
            # build must not call a slot "missing" an hour after it fired.
            row["state"] = "not_yet" if now < due + datetime.timedelta(hours=3) else "missing"
        rows.append(row)
    return rows


def state_word(row):
    """The one word a reader scans for."""
    if row["state"] == "published":
        if row["scan"] == "degraded":
            w = "DEGRADED %s" % (row["scan_n"] if row["scan_n"] is not None else "")
        elif row["scan"] == "failed":
            w = "FAILED"
        else:
            w = "OK"
        if row.get("run_status") == "late":
            w += " · LATE" + (" %d min" % row["lag_min"] if isinstance(row.get("lag_min"), int) else "")
        if row.get("consistent") is False:
            w += " · status disagrees"
        return w.strip()
    return {"skipped": "SKIPPED", "missing": "MISSING", "not_yet": "not yet",
            "not_scheduled": "no session"}.get(row["state"], row["state"] or "?")


def session_dates():
    """Every date that has a fleet artifact, newest last (the dated families)."""
    dates = set()
    for d in J.dated_dirs("daily-screens"):
        dates.add(d)
    for fam in ("daily-briefs", "earnings", "ntrt", "us-eod"):
        root = os.path.join(J.REPO, fam)
        if os.path.isdir(root):
            for n in os.listdir(root):
                m = re.match(r"^(\d{4}-\d{2}-\d{2})", n)
                if m:
                    dates.add(m.group(1))
    return sorted(d for d in dates if J.DATE_RE.match(d))


def ledger_rows(date):
    path = os.path.join(J.REPO, "derived", date, "ledger.jsonl")
    out = []
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                if "_meta" in rec:
                    continue
                out.append(rec)
    except (OSError, ValueError):
        pass
    return out


def csv_rows(rel):
    path = os.path.join(J.REPO, rel)
    return J.read_csv_rows(path) if os.path.exists(path) else []


def pattern_matches(pattern, rel):
    return fnmatch.fnmatch(rel, pattern)
