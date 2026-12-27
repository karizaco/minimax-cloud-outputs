#!/usr/bin/env python3
"""Exceptions - only what needs a human's eye today, and where the routines disagree.

Why: a trading day publishes ~40 narrative files (2026-12-23: ~151,000 words). Almost all of
it is routine. What a reader needs first is the short list of things that are NOT routine:

  fleet      a slot that should have published and did not; an artifact whose scan line
             and front matter disagree about its own status; a late run; a skip whose
             stated reason contradicts the calendar
  names      a name that three or more pre-market routines saw; a large move that NO
             routine explained; a large pre-market move the earnings scanner did not look up
  conflicts  the same name published with different pre-market moves by different
             routines; a name one routine explains and another calls unexplained

Every row is copied from a named artifact. A conflict is a DISAGREEMENT, not an error:
the routines pull at different minutes (08:00 / 08:30 / 08:34 / 08:45 ET) and the tape
moves between them. The list says the reader will meet two numbers, and which ones.

  python3 scripts/build_exceptions.py            # every session with a ledger
  python3 scripts/build_exceptions.py 2026-12-24 # one session
  python3 scripts/build_exceptions.py --check
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joinlib as J  # noqa: E402
import _fleetview as F  # noqa: E402
import build_ledger as BL  # noqa: E402

OUT_ROOT = "derived"
GAP_SPREAD_PP = 1.5        # a spread below this is pull-time noise, not a disagreement
GAP_FLOOR = 3.0            # a name must have moved at least this much somewhere to matter
BIG_MOVE = 15.0            # |settled change| or |pre-market move| that deserves an explanation
MIN_CAP_USD = 300e6        # below this a 15% day is common enough to be noise
MIN_DOLLAR_VOL = 2e6
CONFIRM_MIN = 3

NO_CATALYST_MARKERS = ("no catalyst", "not looked up", "not performed", "none captured",
                       "outside the per-run budget", "pending catalyst")


def _f(v):
    if isinstance(v, (int, float)):
        return float(v)
    return J.to_float(v) if v is not None else None


def _catalyst_text(v):
    """A real catalyst string, or None for a blank or an explicit 'nothing found'."""
    if v is None:
        return None
    s = str(v).strip()
    if not s or s in ("—", "-", "null", "None") or s.lower() in ("false", "n", "no"):
        return None
    low = s.lower()
    if any(m in low for m in NO_CATALYST_MARKERS):
        return None
    return s


def premarket_views(date):
    """{ticker: {family: {"gap": float|None, "catalyst": str|None, "says_none": bool}}}"""
    out = {}

    def put(t, fam, gap, cat, says_none=False):
        if not t:
            return
        out.setdefault(t.upper(), {})[fam] = {"gap": gap, "catalyst": cat, "says_none": says_none}

    for t, e in BL.read_earnings(date).items():
        put(t, "earnings #15", e.get("pre_mkt_pct"), _catalyst_text(e.get("catalyst")),
            e.get("catalyst_status") == "not_looked_up")
    for r in F.csv_rows("ntrt/%s.csv" % date):
        put(r.get("ticker"), "NTRT #25", _f(r.get("premarket_change_pct")),
            _catalyst_text(r.get("catalyst")))
    for r in F.csv_rows("daily-briefs/%s-pre-market.csv" % date):
        cat = _catalyst_text(r.get("setup_theme")) if str(r.get("has_news", "")).lower() == "true" else None
        put(r.get("ticker"), "brief #26", _f(r.get("gap_pct")), cat)
    for r in F.csv_rows("daily-screens/%s/pre-market-gapper.csv" % date):
        put(r.get("ticker"), "gapper #08", _f(r.get("pm_gap_pct")), None)
    path = os.path.join(J.REPO, "preopen-feed", "%s-0830.jsonl" % date)
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    rec = json.loads(line)
                except ValueError:
                    continue
                why = rec.get("why")
                put(rec.get("ticker"), "pre-open #92a", _f(rec.get("pct")),
                    _catalyst_text(why), why in (None, ""))
    return out


def gap_conflicts(views):
    rows = []
    for t, fams in views.items():
        gaps = {f: v["gap"] for f, v in fams.items() if v["gap"] is not None}
        if len(gaps) < 2 or max(abs(g) for g in gaps.values()) < GAP_FLOOR:
            continue
        hi, lo = max(gaps.values()), min(gaps.values())
        spread = hi - lo
        # A sign flip only counts when BOTH sides moved: +3.40 against -0.04 is a flat
        # print, not two routines disagreeing about direction.
        same_sign = not (hi >= 1.0 and lo <= -1.0)
        # The spread scales with the move: 2 pp on a 120% gapper is pull-time noise,
        # 2 pp on a 4% gap is half the move.
        bar = max(GAP_SPREAD_PP, 0.15 * max(abs(hi), abs(lo)))
        if spread >= bar or not same_sign:
            rows.append({"ticker": t, "spread_pp": round(spread, 2), "sign_flip": not same_sign,
                         "values": {f: round(g, 2) for f, g in sorted(gaps.items())}})
    rows.sort(key=lambda r: (not r["sign_flip"], -r["spread_pp"]))
    return rows


def catalyst_conflicts(views):
    rows = []
    for t, fams in views.items():
        explained = {f: v["catalyst"] for f, v in fams.items() if v["catalyst"]}
        unexplained = [f for f, v in fams.items() if v["says_none"] and not v["catalyst"]]
        biggest = max((abs(v["gap"]) for v in fams.values() if v["gap"] is not None), default=0)
        if explained and unexplained and biggest >= 5:
            rows.append({"ticker": t, "move": round(biggest, 2), "explained_by": explained,
                         "unexplained_in": sorted(unexplained)})
    rows.sort(key=lambda r: -r["move"])
    return rows


def unexplained_movers(date, views, ledger):
    """Large settled moves on a liquid name that no routine published a catalyst for."""
    explained = {t for t, fams in views.items() if any(v["catalyst"] for v in fams.values())}
    for rec in ledger:
        if _catalyst_text(rec.get("catalyst")) or _catalyst_text(rec.get("in_play_catalyst")):
            explained.add(rec["ticker"].upper())
    rows = []
    for r in F.csv_rows("us-eod/%s.csv" % date):
        t = (r.get("ticker") or "").upper()
        chg = _f(r.get("change_pct"))
        cap = _f(r.get("market_cap_usd")) or _f(r.get("market_cap"))
        dv = _f(r.get("avg_daily_dollar_volume"))
        if chg is None or abs(chg) < BIG_MOVE or t in explained:
            continue
        if cap is None or cap < MIN_CAP_USD or (dv is not None and dv < MIN_DOLLAR_VOL):
            continue
        rows.append({"ticker": t, "change_pct": round(chg, 2), "market_cap_usd": cap,
                     "name": (r.get("name") or "")[:40]})
    rows.sort(key=lambda r: -abs(r["change_pct"]))
    return rows[:10]


def not_looked_up(date):
    rows = []
    for t, e in BL.read_earnings(date).items():
        g = e.get("pre_mkt_pct")
        if e.get("catalyst_status") == "not_looked_up" and g is not None and abs(g) >= BIG_MOVE:
            rows.append({"ticker": t, "pre_mkt_pct": round(g, 2)})
    rows.sort(key=lambda r: -abs(r["pre_mkt_pct"]))
    return rows[:10]


def confirmed(date):
    rows = []
    for r in F.csv_rows("derived/%s/confirmation.csv" % date):
        try:
            n = int(r.get("n_families") or 0)
        except ValueError:
            continue
        if n >= CONFIRM_MIN:
            rows.append({"ticker": r.get("ticker"), "n": n, "families": r.get("families")})
    rows.sort(key=lambda r: (-r["n"], r["ticker"]))
    return rows


def fleet_exceptions(status, trading):
    out = {"missing": [], "disagrees": [], "late": [], "skip_contradicts_calendar": [],
           "degraded": []}
    for r in status:
        if r["state"] == "missing":
            out["missing"].append(r)
        if r["state"] == "published" and r.get("consistent") is False:
            out["disagrees"].append(r)
        if r.get("run_status") == "late":
            out["late"].append(r)
        if r["state"] == "published" and r.get("scan") == "degraded":
            out["degraded"].append(r)
        if (r["state"] == "skipped" and trading and r.get("reason")
                and "market is closed" in r["reason"].lower()
                and "holiday" not in r["reason"].lower()):
            out["skip_contradicts_calendar"].append(r)
    return out


def build_one(date, records=None):
    status = F.fleet_status(date, records=records)
    trading = F.is_trading_day(date)
    views = premarket_views(date)
    ledger = F.ledger_rows(date)
    data = {
        "date": date,
        "trading_day": trading,
        "fleet": fleet_exceptions(status, trading),
        "confirmed": confirmed(date),
        "unexplained_movers": unexplained_movers(date, views, ledger) if trading else [],
        "not_looked_up": not_looked_up(date),
        "gap_conflicts": gap_conflicts(views),
        "catalyst_conflicts": catalyst_conflicts(views),
        "families_read": sorted({f for v in views.values() for f in v}),
    }
    # The HEADLINE count is what a reader must act on: the fleet and the names. The
    # conflicts are context and are counted apart, so a noisy tape cannot bury a miss.
    data["count"] = (sum(len(v) for k, v in data["fleet"].items() if k != "degraded")
                     + len(data["unexplained_movers"]) + len(data["not_looked_up"]))
    data["conflicts"] = len(data["gap_conflicts"]) + len(data["catalyst_conflicts"])
    return data


def _fmt_cap(c):
    if c is None:
        return "—"
    return "$%.1fB" % (c / 1e9) if c >= 1e9 else "$%.0fM" % (c / 1e6)


def render_md(d):
    L = []
    A = L.append
    A("# Exceptions — %s" % d["date"])
    A("")
    have_conf = os.path.exists(os.path.join(J.REPO, "derived", d["date"], "confirmation.csv"))
    A(J.provenance("derived read of the session's artifacts, %s the ledger, the skip markers "
                   "and the run records; no source file is modified"
                   % ("`derived/%s/confirmation.csv`," % d["date"] if have_conf
                      else "(no confirmation view for this session),"),
                   "session %s · %d exception(s), %d routine conflict(s) · pre-market families read: %s"
                   % (d["date"], d["count"], d["conflicts"], ", ".join(d["families_read"]) or "none")))
    A("")
    if not d["trading_day"]:
        A("**No US session on this date** (a weekend or a holiday). Only the fleet section applies.")
        A("")
    A("> **Read this before the lists.** These are the items that are NOT routine. A conflict")
    A("> is a disagreement between routines that pulled at different minutes, not proof that")
    A("> either is wrong. An *unexplained* move means no routine published a catalyst for it -")
    A("> it does not mean there was none. Nothing here is a direction, a size or a recommendation.")
    A("")

    fl = d["fleet"]
    A("## Fleet")
    A("")
    if not any(fl[k] for k in ("missing", "disagrees", "late", "skip_contradicts_calendar")):
        A("Every scheduled slot either published or declined with a marker, and every artifact")
        A("describes its own status one way. %d published artifact(s) declared degraded sources."
          % len(fl["degraded"]))
    else:
        A("| Slot | Routine | Exception | Detail |")
        A("|---|---|---|---|")
        for r in fl["missing"]:
            A("| %s | %s | missing | no artifact and no skip marker |" % (r["slot"], r["label"]))
        for r in fl["skip_contradicts_calendar"]:
            A("| %s | %s | skip reason contradicts the calendar | %s |"
              % (r["slot"], r["label"], r["reason"][:120].replace("|", "/")))
        for r in fl["late"]:
            A("| %s | %s | late | %s |" % (r["slot"], r["label"],
              ("%s min after the slot" % r["lag_min"]) if r.get("lag_min") is not None else "labelled late"))
        for r in fl["disagrees"]:
            A("| %s | %s | status disagrees | scan line `%s`, artifact `%s` |"
              % (r["slot"], r["label"], F.state_word(dict(r, consistent=True)), r["artifact"]))
        A("")
        A("**What this means.** A *missing* slot has neither an artifact nor a marker - the")
        A("repo cannot tell a failed run from a run that never fired. A *status disagreement* is")
        A("an artifact whose scan line and front matter (or body `Status:`) claim different")
        A("states; read its source-health section, not its banner. %d artifact(s) published"
          % len(fl["degraded"]))
        A("with degraded sources and are not listed here - degradation is routine, a")
        A("contradiction is not.")
    A("")

    A("## Names")
    A("")
    if d["confirmed"]:
        A("**Seen by %d+ pre-market routines** (the session's `confirmation.md`):" % CONFIRM_MIN)
        A("")
        A("| Ticker | Routines | Which |")
        A("|---|---|---|")
        for r in d["confirmed"][:12]:
            A("| %s | %d | %s |" % (r["ticker"], r["n"], (r["families"] or "").replace("|", ", ")))
        A("")
    if d["unexplained_movers"]:
        A("**Large settled moves no routine explained** (absolute change >= %.0f%%, cap >= %s):"
          % (BIG_MOVE, _fmt_cap(MIN_CAP_USD)))
        A("")
        A("| Ticker | Name | Change % | Market cap |")
        A("|---|---|---|---|")
        for r in d["unexplained_movers"]:
            A("| %s | %s | %+.2f | %s |" % (r["ticker"], r["name"].replace("|", "/"),
                                           r["change_pct"], _fmt_cap(r["market_cap_usd"])))
        A("")
    if d["not_looked_up"]:
        A("**Large pre-market moves the earnings scanner did not look up** (`earnings/%s-reactions.md`):"
          % d["date"])
        A("")
        A("| Ticker | Pre-market % |")
        A("|---|---|")
        for r in d["not_looked_up"]:
            A("| %s | %+.2f |" % (r["ticker"], r["pre_mkt_pct"]))
        A("")
    if not (d["confirmed"] or d["unexplained_movers"] or d["not_looked_up"]):
        A("No name met any of the three rules.")
        A("")
    A("**What this means.** A name on several routines is *corroborated* - it persisted across")
    A("their different clocks - not *recommended*. An unexplained move is a gap in the fleet's")
    A("research, worth a lookup before it is worth an opinion.")
    A("")

    A("## Conflicts between routines")
    A("")
    if d["gap_conflicts"]:
        A("**Different pre-market moves for the same name** (spread >= the larger of %.1f pp and 15%% "
          "of the move, or opposite signs both beyond 1%%):" % GAP_SPREAD_PP)
        A("")
        A("| Ticker | Spread (pp) | Values by routine |")
        A("|---|---|---|")
        for r in d["gap_conflicts"][:12]:
            vals = "; ".join("%s %+.2f" % (f, v) for f, v in r["values"].items())
            A("| %s | %.2f%s | %s |" % (r["ticker"], r["spread_pp"],
                                       " (sign flip)" if r["sign_flip"] else "", vals))
        if len(d["gap_conflicts"]) > 12:
            A("")
            A("... and %d more in `exceptions.json`." % (len(d["gap_conflicts"]) - 12))
        A("")
    if d["catalyst_conflicts"]:
        A("**Explained by one routine, unexplained in another:**")
        A("")
        A("| Ticker | Move % | Explained by | Unexplained in |")
        A("|---|---|---|---|")
        for r in d["catalyst_conflicts"][:10]:
            fam, text = next(iter(sorted(r["explained_by"].items())))
            A("| %s | %.2f | %s: %s | %s |" % (r["ticker"], r["move"], fam,
              text[:90].replace("|", "/"), ", ".join(r["unexplained_in"])))
        A("")
    if not (d["gap_conflicts"] or d["catalyst_conflicts"]):
        A("No two routines disagreed past the thresholds.")
        A("")
    A("**What this means.** The routines pull at different minutes, so some spread is the tape")
    A("moving, not an error. What a reader should take from it: the same name will appear with")
    A("different numbers in different files, and the file with the later pull is the fresher one.")
    A("A sign flip is worth checking, because it usually means one routine measured from the")
    A("wrong reference close.")
    A("")
    A("## Method and caveats")
    A("")
    A("| Rule | Threshold |")
    A("|---|---|")
    A("| gap conflict | at least two routines priced the name, one moved >= %.0f%%; spread >= max(%.1f pp, 15%% of the move), or opposite signs both beyond 1%% |" % (GAP_FLOOR, GAP_SPREAD_PP))
    A("| unexplained settled move | `us-eod` absolute change >= %.0f%%, cap >= %s, ADV >= $%.0fM, no catalyst in any routine |" % (BIG_MOVE, _fmt_cap(MIN_CAP_USD), MIN_DOLLAR_VOL / 1e6))
    A("| not looked up | `earnings/<date>-reactions.md` catalyst cell says no lookup, absolute pre-market move >= %.0f%% |" % BIG_MOVE)
    A("| confirmed | `confirmation.csv` n_families >= %d |" % CONFIRM_MIN)
    A("| fleet | `_fleetview.fleet_status`: the schedule in `scripts/build_run_ledger.py`, the skip markers, the run records |")
    A("")
    return "\n".join(L) + "\n"


def candidate_dates():
    # A session the derived ledger was built for - the same set the Today page uses, so
    # every exceptions page has a Today page beside it and no weekend gets a directory.
    return [d for d in F.session_dates()
            if os.path.exists(os.path.join(J.REPO, "derived", d, "ledger.jsonl"))]


def main(argv):
    check = "--check" in argv
    dates = [a for a in argv[1:] if J.DATE_RE.match(a)] or candidate_dates()
    records = F.load_records()
    total = 0
    for d in dates:
        data = build_one(d, records=records)
        total += data["count"]
        if check:
            continue
        base = os.path.join(J.REPO, OUT_ROOT, d)
        J.write_if_changed(os.path.join(base, "exceptions.md"), render_md(data))
        J.write_json(os.path.join(base, "exceptions.json"), data)
    print("exceptions: %d session(s), %d exception(s)%s" % (len(dates), total,
                                                          " (check only)" if check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
