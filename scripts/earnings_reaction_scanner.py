#!/usr/bin/env python3
"""
Cron #15 earnings-reaction-scanner — production pipeline (Cloud).

Replaces the skill's absent MCP tools (mcp__tradingview-advanced__*,
mcp__financekit__*, mcp__stocktwits__*) with the TradingView PUBLIC screener,
which was verified working on 2026-10-24.

Emits the artifact to /workspace/earnings/<date>-reactions.md and a catalyst
target list to /workspace/earnings/<date>-catalyst-targets.json.

ARTIFACT CONTRACT v3 (REACTION_ARTIFACT_V3) - REACTION_ARTIFACT_V2 is the
grandfathered predecessor and the fetch ladder accepts either - the contract
lives in the REPO
skill `cloud-prompts/skills/earnings-reaction-scanner/SKILL.md`, which the cron
fetches at RUN time, so an edit there lands on the next fire with no redeploy.
This file is the executable form of that contract:

  * every published row carries ref_close_source, ref_close_asof and
    us_tradeable, plus a move_vs_avg_daily column;
  * a row whose reference close is older than the previous session is DROPPED
    and the drop is counted in rows_dropped_stale_ref;
  * a `## Actionable read` block sits above the tables;
  * each name appears EXACTLY ONCE, in exactly one table, with its catalyst in
    that row's last column — there is no separate `## Catalysts` section;
  * `degraded_sources` counts each degraded source separately, and the chat
    reply's `errors:` must equal that count.

The US universe is scanned in SIX passes, not five: Pass B2 is the US
PRE-MARKET gap scan ("gapped today, flat yesterday"), added after the measured
2026-11-13 failure in which a name that was flat in the prior session and is
not a $20bn mega-cap (LFTO, SBC) fell through Pass A and Pass B and was
missed by the routine that exists to catch same-session earnings reactions.
The ARTIFACT FORMAT is unchanged - only the coverage grew, so the capability
marker moved to REACTION_ARTIFACT_V3 with the `Move vs guidance change`
descriptor (2026-12-02).

Verified behaviours this script encodes (see memory topic
`earnings-calendar-data-path`):
  * `change` on ILLIQUID rows is computed against a STALE reference close.
    Tell: `change` == `Perf.W` exactly and `Perf.1D` is null. A volume floor
    removes the bogus rows (MRNA.SIX vol=25 showed +71.77%; the US line
    moved -1.25%).
  * `country` is the reliable primary-listing filter. `exchange` codes in the
    public scanner differ from the skill's priority table (EURONEXT covers
    FR/NL/BE/PT/IE, EUROTLX for IT, BX for CH, OMXCOP for DK, OMXHEX for FI,
    GPW for PL, VIE for AT, ATHEX for GR).
  * `earnings_release_date` = MOST RECENT report date; `earnings_release_next_date`
    = next scheduled. This replaces the absent financekit earnings calendar.
  * A Yahoo daily bar's ET TIME-OF-DAY STAMP SHIFTS BY ONE HOUR ACROSS A DST
    BOUNDARY (a US bar is stamped at the market open: 09:30 ET in summer,
    10:30 ET in winter; an ASX bar is stamped at the session open: 19:00 ET
    before the change, 18:00 ET after). Selecting bars by a modal time-of-day
    therefore keeps the OLDER bars and discards the NEWEST ones. Measured
    2026-11-03: 66 US rows and 21 ASX rows were dropped as `stale_reference`
    purely because of that filter, and 2026-11-04 lost 24 of 25 ASX rows on a
    healthy tape. Session selection is by DATE here, never by stamp.
"""
import json, subprocess, time, datetime, os, sys, re, html

# ==== PURE-HELPERS-BEGIN ============================================================
# ==== THE GAP-TO-RAISE DESCRIPTOR (2026-12-02) ============================
# The arithmetic lives in ONE place in the fleet - cloud-prompts/_shared/
# gap_fundamentals.py in the migration repo - so the routines that publish it
# cannot drift. This pipeline is fetched STANDALONE (one file, into
# /workspace/scripts/), so it loads the helper from disk and falls back to the
# identical local definition when the helper is not there: the measure must
# never be missing from a board.
GAP_FUNDAMENTALS_MARKER = "GAP_FUNDAMENTALS_V1"


def _load_gap_fundamentals():
    """Import the shared helper from the usual places, or None."""
    import importlib.util
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "gap_fundamentals.py"),
                 "/workspace/gap_fundamentals.py",
                 "/workspace/scripts/gap_fundamentals.py",
                 "/workspace/_shared/gap_fundamentals.py"):
        if not os.path.exists(cand):
            continue
        try:
            spec = importlib.util.spec_from_file_location("gap_fundamentals", cand)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if getattr(mod, "GAP_FUNDAMENTALS_V1", None) == GAP_FUNDAMENTALS_MARKER:
                return mod
        except Exception:
            continue
    return None


_GF = _load_gap_fundamentals()
REFRAME_RATIO = 5.0


def _num(v):
    """A number out of a cell, or None. Never raises."""
    if v is None:
        return None
    try:
        return float(str(v).strip().replace(",", "").replace("$", "").replace("%", ""))
    except Exception:
        return None


def guidance_delta_pct(prior, new):
    """The % change in a guided metric, from its two midpoints.

    None when either midpoint is missing or the prior is zero - a % change off
    a zero base is not a number, and publishing one would be a fabrication.
    """
    p, n = _num(prior), _num(new)
    if p is None or n is None or p == 0:
        return None
    return (n - p) / abs(p) * 100.0


def gap_to_raise_ratio(gap_pct, revenue_delta_pct=None, eps_delta_pct=None):
    """The move measured against the guidance change it prices.

    Returns (ratio, denominator_label) or (None, None). The denominator is
    NAMED, because 11.7x of a revenue raise is not 11.7x of an EPS raise. The
    revenue raise is preferred; the EPS raise is the fallback.
    """
    g = _num(gap_pct)
    if g is None:
        return None, None
    rd = _num(revenue_delta_pct)
    if rd is not None and rd != 0:
        return abs(g) / abs(rd), "revenue"
    ed = _num(eps_delta_pct)
    if ed is not None and ed != 0:
        return abs(g) / abs(ed), "EPS"
    return None, None


def is_reframing(ratio):
    """A move this many times the guidance change is a RE-RATING of the story."""
    r = _num(ratio)
    return r is not None and r >= REFRAME_RATIO


if _GF is not None:
    # The canonical helper wins when it is on disk: ONE definition of the
    # arithmetic, so the number cannot drift between the routines.
    guidance_delta_pct = _GF.guidance_delta_pct
    gap_to_raise_ratio = _GF.gap_to_raise_ratio
    is_reframing = _GF.is_reframing
    REFRAME_RATIO = getattr(_GF, "REFRAME_RATIO", REFRAME_RATIO)


# THE GUIDANCE CHANGE IN THE CATALYST CELL. The agent read the issuer's own
# release, so the cell names the PRIOR and the NEW guide; the delta and the
# ratio are DERIVED here, never typed. A cell that names no guidance change
# carries no pair, a price target is not a guidance change, and a pair whose
# two sides carry different units is not comparable - all three publish
# n/a, never 0%.
_GUID_WORD = re.compile(r"guidance|guide|outlook|forecast", re.I)
_GUID_METRIC = re.compile(r"(revenue|sales|top[- ]?line|eps|earnings per share)", re.I)
_GUID_NUM = (r"\$?-?\d[\d,]*(?:\.\d+)?"
             r"(?:\s*[-\u2013]\s*\$?-?\d[\d,]*(?:\.\d+)?)?[MBmk]?")
_GUID_PAIR = re.compile(
    r"(" + _GUID_NUM + r")\s*(->|\u2192|\bto\b|\bfrom\b)\s*(" + _GUID_NUM + r")",
    re.I)


def _midpoint(tok):
    """The midpoint of a number or a range, and the unit it carried."""
    s = tok.strip()
    unit = ""
    m = re.search(r"([MBmk])\s*$", s)
    if m:
        unit = m.group(1).upper()
        s = s[:m.start()].strip()
    vals = [v for v in (_num(p) for p in re.split(r"\s*[-\u2013]\s*", s)) if v is not None]
    if not vals:
        return None, ""
    return sum(vals) / len(vals), unit


def parse_guidance_pairs(text):
    """The guidance changes a name was moved by, from its catalyst cell.

    Returns {"rev": (prior, new), "eps": (prior, new)} - the midpoints the
    agent read off the release. An empty dict means the cell named no
    guidance change, which publishes as n/a.
    """
    out = {}
    if not text:
        return out
    t = str(text)
    if not _GUID_WORD.search(t):
        return out
    if re.search(r"price\s*target|target\s*price", t, re.I):
        return out
    for m in _GUID_PAIR.finditer(t):
        # The ORDER depends on the connector: "from A to B" and "A -> B" give
        # (prior, new), while "raised to B from A" gives (new, prior).
        prior, unit_p = _midpoint(m.group(1))
        new, unit_n = _midpoint(m.group(3))
        if m.group(2).lower().startswith("from"):
            prior, new = new, prior
            unit_p, unit_n = unit_n, unit_p
        if prior is None or new is None or prior == 0:
            continue
        if unit_p != unit_n:
            continue
        ctx = t[max(0, m.start() - 60):m.start()]
        mm = None
        for mm in _GUID_METRIC.finditer(ctx):
            pass
        metric = mm.group(1).lower() if mm else ""
        key = "rev" if metric in ("revenue", "sales", "top-line", "top line") else (
            "eps" if metric in ("eps", "earnings per share") else None)
        if key is None:
            continue
        out.setdefault(key, (prior, new))
    return out


def guidance_ratio_cell(name, region, move):
    """Move vs guidance change: the reaction against the guidance change it prices.

    A DESCRIPTOR, never a filter: the name is published either way and the
    reader decides. n/a means the guidance change was not sourced - it is
    never 0%, because a zero is a claim the source did not make.
    """
    e = catalog_entry(name, region)
    if not e:
        return "n/a"
    g = e.get("guid") or {}
    rev = guidance_delta_pct(*g["rev"]) if g.get("rev") else None
    eps = guidance_delta_pct(*g["eps"]) if g.get("eps") else None
    ratio, label = gap_to_raise_ratio(move, rev, eps)
    if ratio is None:
        return "n/a"
    cell = "%.1fx %s" % (ratio, label)
    if is_reframing(ratio):
        cell += " RE-RATING"
    return cell
# Everything between these two markers is side-effect free: no network call is
# made, no file is written and no process is re-executed (the self-heal CALL
# sits below the END marker). The regression tests import THIS EXACT BLOCK, so
# they test the shipped code rather than a copy of it - and they can never
# trigger the self-heal, which would otherwise overwrite the file under test.
#
# Two suites load it: `tools/test_reaction_contract.py` in the migration repo
# and `scripts/test_earnings_scanner.py` in this one (run by the pre-commit
# hook). Both exec it with TRIPWIRES on subprocess/os, so a statement here that
# touches the network, the filesystem or the process table fails them loudly.
#
# What "side-effect free" means here: functions that WOULD fetch something
# (the Yahoo layer, the screener call, the self-heal) are DEFINED in this
# block, never CALLED at load time. The block is SELF-CONTAINED at load time:
# every name it needs to execute is defined inside it. A few functions read
# RUN STATE at call time (NOW_ET, catalysts, TARGET_SET, CAL, PREV_SESSION);
# those names get
# harmless defaults here, the run below assigns the real values, and a test
# sets them directly.
#
# 2026-11-15: the block was widened from "the session/date helpers" to every
# definition above the first screener pass, plus the catalyst merge, so the
# Yahoo breaker and the region-matched catalyst merge are testable. Moving a
# `def` earlier changes nothing at run time - only the self-heal CALL had to
# move down with the END marker, and it still runs before the first pass.

# Bump this on every behavioural change. The self-heal guard below compares it
# against the copy in the shared repo.
SCRIPT_VERSION = "2026-12-27.1"
# CAPABILITY MARKER. The fetch ladder must demand it: a stale CDN blob can
# carry an older SCRIPT_VERSION and still parse, so SCRIPT_VERSION alone is
# not a sufficient test for "this copy has the v2 contract".
ARTIFACT_CONTRACT = "REACTION_ARTIFACT_V3"
SELF_HEALED = {"done": False, "from": None, "to": None, "source": None}

RAW_REPO = "https://raw.githubusercontent.com/karizaco/minimax-cloud-outputs"
API_OWNER = "karizaco"
API_REPO = "minimax-cloud-outputs"
SCRIPT_PATH = "scripts/earnings_reaction_scanner.py"


try:  # ET is UTC-5 in winter and UTC-4 in summer. A fixed offset mislabeled
    from zoneinfo import ZoneInfo      # every fire from 2026-11-01 to 2026-03-08
    ET = ZoneInfo("America/New_York")
except Exception:
    ET = datetime.timezone(datetime.timedelta(hours=-4))
UTC = datetime.timezone.utc
# REPLAY HOOK (test only). `SCAN_DATE_ET=YYYY-MM-DD` re-runs the pipeline as if
# it had fired at 08:03 ET on that date, and `REACTION_OUT_ROOT` redirects the
# output tree, so a REPLAY CAN NEVER overwrite a published artifact.
REPLAY_DATE = os.environ.get("SCAN_DATE_ET") or ""
_OUT_ROOT = os.environ.get("REACTION_OUT_ROOT", "/workspace")
RUN_DATE = REPLAY_DATE or datetime.datetime.now(ET).strftime("%Y-%m-%d")
OUT_DIR = f"{_OUT_ROOT}/earnings"
CAT_DIR = f"{_OUT_ROOT}/catalog/catalysts"

US_VENUES = ["NASDAQ", "NYSE", "AMEX", "NYSEArca", "ARCA", "PCX", "BATS", "IEX"]
US_DROP = {"OTC", "PINK", "OTCBB", "GREY", "OTC MKTS", "OTCM", "CBOE"}

# market -> (home country for the country filter, keep-venue list, Yahoo suffix)
EU_MARKETS = {
    "uk":          ("United Kingdom",   ["LSE"],                              ".L"),
    "germany":     ("Germany",          ["XETR", "FWB", "MUN", "HAM", "HAN", "DUS", "GETTEX", "SWB"], ".DE"),
    "france":      ("France",           ["EURONEXT"],                         ".PA"),
    "netherlands": ("Netherlands",       ["EURONEXT"],                         ".AS"),
    "belgium":     ("Belgium",          ["EURONEXT"],                         ".BR"),
    "portugal":    ("Portugal",         ["EURONEXT"],                         ".LS"),
    "ireland":     ("Ireland",          ["EURONEXT"],                         ".IR"),
    "italy":       ("Italy",            ["EUROTLX", "MIL"],                   ".MI"),
    "switzerland": ("Switzerland",      ["BX", "SIX"],                        ".SW"),
    "spain":       ("Spain",            ["BME"],                              ".MC"),
    "sweden":      ("Sweden",           ["OMXSTO"],                           ".ST"),
    "norway":      ("Norway",           ["OSL"],                              ".OL"),
    "denmark":     ("Denmark",          ["OMXCOP"],                           ".CO"),
    "finland":     ("Finland",          ["OMXHEX"],                           ".HE"),
    "poland":      ("Poland",           ["GPW"],                              ".WA"),
    "austria":     ("Austria",          ["VIE"],                              ".VI"),
    "greece":      ("Greece",           ["ATHEX"],                            ".AT"),
}
ASX_SUFFIX = ".AX"

# ---------------------------------------------------------------- run mode
# "scan"   the 08:00 ET scan (default): US + EU/UK + AU + APAC/Gulf.
# "settle" the 12:15 ET settlement pass: the EU/UK session has CLOSED, so the
#          same rows are republished with their SETTLED close and move, and the
#          08:00 ET scan move is carried alongside so the reader can see how
#          much of the reaction actually survived. The US session is OPEN at
#          12:15 ET, so the US passes are skipped entirely - publishing a live
#          US intraday price as a "close" is worse than publishing nothing.
RUN_MODE = "scan"
if "--mode" in sys.argv:
    _mi = sys.argv.index("--mode")
    if _mi + 1 < len(sys.argv):
        RUN_MODE = sys.argv[_mi + 1]
SETTLE_MODE = (RUN_MODE == "settle")
OUT_NAME = f"{RUN_DATE}-reactions-settled.md" if SETTLE_MODE else f"{RUN_DATE}-reactions.md"
MORNING_ARTIFACT = f"{RUN_DATE}-reactions.md"

# ------------------------------------------------------- APAC / Gulf markets
# Added 2026-11-11. Every market here CLOSES BEFORE the 08:00 ET fire, so they
# take the same SETTLED treatment as ASX and carry no live-session caveat:
#   India 05:00 ET | Thailand 04:30 | Indonesia 04:00 | Singapore 04:00 |
#   China 02:00 | New Zealand 22:45 the previous day | Saudi Arabia 07:00
# (the EU/UK session, by contrast, is still OPEN at 08:00 ET - it closes
# 11:30 ET in winter - which is why the EU rows carry a settlement state).
#
# Screener market slugs verified live on 2026-11-10/11: india, thailand,
# indonesia, china, singapore, newzealand, ksa. Note `ksa`, NOT `saudiarabia`
# (that slug 404s) and `uae` for the Gulf (its session closes 08:00-09:00 ET,
# so it is NOT included - it would be a live row).
APAC_MARKETS = {
    "india":      ("India",       ["NSE", "BSE"],   ".NS"),
    "thailand":   ("Thailand",    ["SET"],          ".BK"),
    "indonesia":  ("Indonesia",   ["IDX"],          ".JK"),
    "china":      ("China",       ["SSE", "SZSE"],  ".SS"),
    "singapore":  ("Singapore",   ["SGX"],          ".SI"),
    "newzealand": ("New Zealand", ["NZX"],          ".NZ"),
    "ksa":        ("Saudi Arabia", ["TADAWUL"],     ".SR"),
}
# The Yahoo suffix follows the VENUE, not the market: a Shenzhen listing is
# .SZ while a Shanghai one is .SS, and an Indian BSE line is .BO while an NSE
# line is .NS. One suffix per market would silently resolve half the rows -
# and a row whose reference close cannot be resolved is DROPPED.
YAHOO_SUFFIX_BY_EXCHANGE = {
    "NSE": ".NS", "BSE": ".BO", "SSE": ".SS", "SZSE": ".SZ",
    "SET": ".BK", "IDX": ".JK", "SGX": ".SI", "NZX": ".NZ", "TADAWUL": ".SR",
}

# The countries a published foreign row can come from. Used to bound the US
# line index (which US-listed line corresponds to a foreign issuer).
FOREIGN_HOME_COUNTRIES = ([v[0] for v in EU_MARKETS.values()] + ["Australia"]
                          + [v[0] for v in APAC_MARKETS.values()])

MIN_VOLUME = 10000          # removes stale-reference rows (validated) - DO NOT LOWER
# ---- Pass B2: the US PRE-MARKET gap scan ("gapped today, flat yesterday")
#
# WHY THIS PASS EXISTS - the measured 2026-11-13 failure. The US universe was
# Pass A (the top-250 US names above $20bn) plus Pass B (the PRIOR session's
# movers: |change| >= 3%, market cap > $1bn, close > $5). A name that was FLAT
# in the prior session and is not a $20bn mega-cap falls through BOTH: on
# Friday 2026-11-13 that dropped LFTO (Liftoff Mobile, ~$3.9bn, +25% pre-market
# on a Q3 beat, closed +30.63%) and SBC (SBC Medical Group, ~$549m, +9.6%
# pre-market, closed +37.64%) - two of the day's biggest same-session earnings
# movers - from the routine that exists to catch same-session earnings
# reactions. Pass B2 scans the PRE-MARKET tape of the FULL US universe instead
# of the prior session's regular-hours tape, so "gapped today, flat yesterday"
# is a HIT instead of a hole.
#
# The floors are the ones cron #08's pre-market gapper already measured on this
# SAME scanner and the same market (market cap > $200M, pre-market volume
# >= 20,000 there; 10,000 here, so a mid-cap with a thinner book still
# qualifies). NO session-volume floor is applied: at the 08:00 ET fire the
# regular session has not opened, so `volume` is 0 for every candidate and a
# session-volume filter would empty the pass.
PREMARKET_GAP_MIN_PCT = 5.0          # |pre-market move| that makes a name a candidate
PREMARKET_GAP_MIN_VOLUME = 10000     # pre-market SHARES (NOT session shares)
PREMARKET_GAP_MIN_MCAP = 200000000   # $200M - the mid-cap floor
PREMARKET_GAP_MIN_CLOSE = 2          # $2
SCAN_RETRIES = 3
REF_CLOSE_TOLERANCE_PCT = 0.5   # |implied ref - Yahoo ref| above this = stale reference
PREMARKET_OPEN_ET = datetime.time(4, 0)
PREMARKET_CLOSE_ET = datetime.time(9, 30)
AVG_MOVE_WINDOW = 20             # sessions used for the mean absolute daily move
CATALYST_BUDGET = {"US": 5, "EU": 3, "AU": 2, "APAC": 3}
# Rows per market. The EU/UK table was 28% Sweden over nine runs (73 of 264
# rows) while Belgium and Greece never appeared once - the cap makes the table
# a market census instead of a Nordic index. The overall cap still binds.
EU_MARKET_CAP = 4
APAC_MARKET_CAP = 3
# A name is "due to report" when the screener's NEXT-report date falls inside
# this window. The NEXT date is the reliable half of the field: the LAST-report
# date lags (it read 2025-02-13 for a name that reported the previous day).
EARNINGS_DUE_WINDOW_DAYS = 14

# `type` is the instrument-form signal: TradingView files ADRs as "dr" and
# ordinary shares as "stock" (verified 2026-11-15: BABA and PDD are "dr",
# while NBIS - Nebius Group N.V., whose Class A ORDINARY shares are listed
# directly on Nasdaq - is "stock", as are AEM, TSEM, NVMI, FN, IREN and DPC).
# The old rule ("country != United States => ADR") called all of those ADRs.
# `description` is the second signal.
SCANNER_COLS = ["name", "close", "change", "change_abs", "volume", "market_cap_basic",
                "exchange", "country", "Perf.W", "currency", "type", "description",
                "premarket_change", "postmarket_change", "premarket_close", "premarket_volume",
                "earnings_release_date", "earnings_release_next_date"]
IDX = {c: i for i, c in enumerate(SCANNER_COLS)}

health = {"scanner_calls": 0, "scanner_errors": 0, "yahoo_calls": 0, "yahoo_errors": 0,
          "yahoo_429": 0, "empty_markets": [], "cross_check": {"agree": 0, "mismatch": 0,
          "unverified": 0, "stale": 0, "drift": [], "by_mode": {}, "mismatch_detail": []},
          "premarket_check": {"checked": 0, "within_1pp": 0, "within_3pp": 0,
                              "outliers": [], "unavailable": 0},
          "rows_dropped_stale_ref": 0, "rows_dropped_unresolved_ref": 0,
          "calendar_calls": 0, "calendar_errors": 0, "calendar_symbols": 0,
          "calendar_dates_skipped": 0,   # dates not called after the origin was proven down
          "asx_ann_calls": 0, "asx_ann_errors": 0, "asx_ann_rows": 0,
          "earnings_date_sources": {"catalog": 0, "calendar": 0, "asx": 0,
                                    "screener": 0},
          "earnings_field_stale_rows": 0,
          "calendar_fallback_rows": 0,   # US rows tiered from the screener own fields
          "calendar_fallback_fresh": 0,  # ... of which tiered FRESH (report due/done today)
          "suspect_stale_field_rows": 0, # rows whose published date lags the next-date signal
          "pass_b2": {"candidates": 0, "up": 0, "down": 0, "deduped": 0, "published": 0},
          "eu_venue_duplicates_dropped": 0,
          "eu_backfilled_rows": 0,
          "cross_check_fallback_symbols": 0,
          "us_line_index_ok": True}
DEGRADED = []          # list of (source, detail) - each degraded source counted once
EXCLUDED_SYMBOLS = []  # list of (symbol, reason) - structural gaps, NOT source outages


def degrade(source, detail):
    """Record a degraded source. The reply's `errors:` equals len(DEGRADED)."""
    for s, d in DEGRADED:
        if s == source:
            return
    DEGRADED.append((source, detail))


def status_word(unverifiable, degraded_count):
    """The artifact's `- Status:` word (PROMPT-BLOCKS.md, STATUS CONTRACT).

    Until 2026-12-27 the line read `ok` on every run Yahoo had not blocked - including
    every run whose source-health section counted degraded sources, so the settled files
    of 2026-12-11..24 carried a DEGRADED 1 banner over `Status: ok`. The word now says
    the same thing as the count: `degraded` when any source degraded the run.
    """
    if unverifiable:
        return "reference_close_unverifiable"
    return "degraded" if degraded_count > 0 else "ok"


def exclude(symbol, reason):
    """Record a symbol that CANNOT be published - and keep it OUT of the degraded count.

    WHY (2026-12-23). A symbol whose base cannot EXIST is a structural fact about
    that symbol, not an outage of the source:

      * XTB-C.WA - Yahoo has no such symbol (404) and the parent line XTB.WA is a
        DIFFERENT share class at a different price, so it cannot be the base.
      * SERN.L - Yahoo's daily feed carries exactly ONE bar for this symbol at
        every window length (3mo, 6mo, 1y, 2y AND 5y all return one bar), so no
        prior session exists to measure against, while the line itself trades.

    Both are permanent, and both used to be counted as degraded SOURCES. The
    2026-12-22 settlement published `errors: 3` of which TWO were one-off symbols
    and only ONE (the dead Nasdaq calendar) was a source problem - the count
    buried the real failures.

    An exclusion is still DROPPED and still counted in rows_dropped_unresolved_ref
    - it is never published unverified - but it is published in source health as
    an exclusion, so `degraded_sources` counts what actually degraded the OUTPUT.
    """
    for s, _r in EXCLUDED_SYMBOLS:
        if s == symbol:
            return
    EXCLUDED_SYMBOLS.append((symbol, reason))


def excluded_symbols_line():
    """The source-health lines for the excluded symbols.

    NOT a numbered list on purpose: the artifact checker counts the degraded
    sources by reading the numbered list, so a numbered list here would inflate
    `degraded_sources` and break the equality with the reply's `errors:`.
    """
    if not EXCLUDED_SYMBOLS:
        return []
    out = [f"- excluded_symbols: {len(EXCLUDED_SYMBOLS)} (rows that cannot be published "
           f"and are NOT source outages - structural gaps in the data itself. Each is "
           f"dropped and counted in rows_dropped_unresolved_ref; none is published "
           f"unverified):"]
    for s, r in EXCLUDED_SYMBOLS:
        out.append(f"  - {s}: {r}")
    return out


# ------------------------------------------------------- the bulk earnings calendar
#
# THE BULK PRIMITIVE, AND THE SOURCE OF RECORD for the US earnings date.
#
# One call to Nasdaq's public earnings calendar answers "did this name report,
# and when" for the WHOLE US market. A per-name search budget can never cover
# that: on the 2026-11-12 fire 10 of the 115 published US rows had reported
# that morning, and the 5-name search budget - which ranked by |gap| and
# ignored the earnings event - covered 5 rows of which 2 had reported the
# PREVIOUS day, while 4 of the 10 same-day reporters (NBIS, YETI, TWST, FPS)
# were never looked up at all.
#
# It is ALSO the source of record, because TradingView's
# `earnings_release_date` is refreshed per company and ASYNCHRONOUSLY: at the
# 08:03 ET scan on 2026-11-12, NBIS - which had reported PRE-OPEN that
# morning - still carried 2026-08-12, the previous quarter. A verdict built on
# that field is not a missing verdict but a FALSE one.
#
# The calendar's `time` field is NOT usable for the pre-open / after-close
# split (measured 2026-11-12: 444 of 448 rows read "time-not-supplied"), so
# freshness is taken from the REPORT DATE, and the artifact's own AMC/PRE_GAP
# tag carries the rest.
EARNINGS_CALENDAR_URL = "https://api.nasdaq.com/api/calendar/earnings?date={d}"
CALENDAR_LOOKBACK_DAYS = 7       # the scan date plus the 7 prior calendar days
CATALYST_TOTAL_CAP = 16          # hard ceiling on the agent's search targets per run
FOREIGN_FLOORS = 8               # EU 3 + AU 2 + APAC 3 - never squeezed


def _calendar_body(date_str):
    """One calendar date's body, or (None, SYMPTOM, TRANSPORT) when it fails.

    WHY THE SYMPTOM IS NAMED (2026-12-24). "the earnings calendar did not answer"
    is true but unreadable: it reads like a market with no reporters. From
    2026-12-18 api.nasdaq.com stopped answering from this egress - the TLS
    handshake COMPLETES (the cert verifies, CN=api.nasdaq.com) and then the
    response never arrives: curl exit 92 under HTTP/2 ("stream not closed
    cleanly"), curl exit 28 (timeout) under HTTP/1.1. A reader must be able to
    tell a BLOCKED ORIGIN from an empty market, so the transport error is
    published, and the second attempt negotiates HTTP/1.1 in case the ALPN
    choice is what the edge drops.

    TRANSPORT is True only when NO body arrived and curl reported a connection
    error - that is the evidence that the ORIGIN is gone. A body that arrived
    but could not be parsed is a PER-DATE failure: the origin answered, so the
    next date is still worth calling (measured: one truncated body must not
    cost the other six dates their reports).

    THE FIRST FAILURE'S CLASSIFICATION IS THE ONE PUBLISHED (2026-12-24, review).
    The HTTP/2 signature (curl exit 92) is the diagnostic; the HTTP/1.1 retry's
    outcome must never OVERWRITE it, or the published symptom degrades to the
    generic timeout and the reader loses the reason.
    """
    url = EARNINGS_CALENDAR_URL.format(d=date_str)
    first = None
    for extra, timeout in (([], 25), (["--http1.1"], 12)):
        r = _curl(["-A", "Mozilla/5.0"] + extra + [url], timeout=timeout)
        body = (r.stdout or "").strip()
        rc = getattr(r, "returncode", None)
        if body and body[0] in "[{":
            return body, None, False
        if first is None:
            if body:
                first = (f"answered with a non-JSON body ({body[:60]!r})", False)
            elif rc == 28:
                first = ("TLS ok, no response (timed out)", True)
            elif rc == 92:
                first = ("TLS ok, HTTP/2 stream closed with INTERNAL_ERROR", True)
            elif rc in (6, 7):
                first = (f"the host did not resolve (curl exit {rc})", True)
            else:
                first = (f"TLS ok, no response (curl exit {rc})", True)
        elif first[1] and rc is not None:
            first = (first[0] + ("; the HTTP/1.1 retry also failed "
                                "(timed out)" if rc == 28 else
                                f"; the HTTP/1.1 retry also failed (curl exit {rc})"),
                     True)
    return None, first[0], first[1]


def fetch_earnings_calendar(dates):
    """{SYMBOL: {date, time, eps, fiscal, name}} - the most recent report per symbol.

    Only the most recent report at or before the scan date is kept, so the map
    answers "when did this name LAST report", which is what the artifact's
    `Last earnings` column publishes.

    THE OUTAGE BEHAVIOUR (2026-12-24, reviewed). The origin can be unreachable
    for DAYS (measured: every fire from 2026-12-18 to 2026-12-23 had zero
    calendar symbols). Three rules, each of which the review caught the first
    version getting wrong:

    1. **A blocked origin is proven, not assumed.** The remaining dates are
       skipped only after TWO consecutive TRANSPORT failures - a single slow
       date must not cost the other six their reports (the first version
       latched after one, and a single 25 s hiccup destroyed the calendar).
    2. **A content-level failure never latches.** A body that arrived but could
       not be parsed is that date's failure alone; the origin answered, so the
       next date is still called.
    3. **The failure is ONE degraded source with the SYMPTOM attached**,
       because the reply's `errors:` counts sources, not dates - and the
       counts published are the CALLS made, the calls that failed and the
       dates skipped, not one number for all three.
    """
    out = {}
    symptom = None
    transport_failures = 0
    skipped = 0
    for d in dates:
        if transport_failures >= 2:
            health["calendar_dates_skipped"] += 1
            skipped += 1
            continue
        body, sym, transport = _calendar_body(d)
        health["calendar_calls"] += 1
        if body is None:
            health["calendar_errors"] += 1
            if symptom is None:
                symptom = sym
            if transport:
                transport_failures += 1
            continue
        try:
            rows = ((json.loads(body).get("data") or {}).get("rows")) or []
        except Exception:
            health["calendar_errors"] += 1
            if symptom is None:
                symptom = "unparsable calendar body"
            continue
        for row in rows:
            sym = str(row.get("symbol") or "").strip().upper()
            if not sym:
                continue
            rec = {"date": d, "time": str(row.get("time") or ""),
                   "eps": str(row.get("epsForecast") or ""),
                   "fiscal": str(row.get("fiscalQuarterEnding") or ""),
                   "name": str(row.get("name") or "")}
            prev = out.get(sym)
            if prev is None or d > prev["date"]:
                out[sym] = rec
    health["calendar_symbols"] = len(out)
    if symptom is not None:
        _notmade = (f"; {skipped} further date(s) were not called after the origin "
                    f"was proven unreachable") if skipped else ""
        degrade("nasdaq_earnings_calendar",
                f"{health['calendar_errors']} of {health['calendar_calls']} called "
                f"date(s) did not answer ({symptom}{_notmade}); the US earnings dates "
                f"fell back to the screener's own fields, whose LAST-report date can "
                f"lag a quarter and whose NEXT-report date is only a SCREEN")
    return out


# ------------------------------------------------------ the ASX announcements feed
#
# THE ASX VERSION OF THE BULK CALENDAR. ONE call returns every announcement the
# exchange published for its last completed session, each with its date, and
# the announcement date IS the report date. Measured 2026-11-15: one day's feed
# is 432 rows - 37 headlines with "results", 51 of them meeting/AGM results.
# The screener's field had a 78-day median age on the ASX rows of the
# 2026-11-12 artifact; this feed closes that gap for AU at one HTTP call.
ASX_ANN_URL = "https://www.asx.com.au/asx/v2/statistics/prevBusDayAnns.do"
# The classifier is POSITIVE: it matches the FORMS of an earnings-report
# announcement and then EXCLUDES the noise that carries the word "results"
# too. One ASX day carried 37 headlines with "results" in them: 51 rows were
# meeting/AGM results ("Results of Meeting", "2026 AGM Results"), plus an
# assay result and an entitlement-offer result. Matching "results" loosely
# dates every AGM as a report; the positive form below found exactly the 3
# real reports (DPM "Reports Q3 2026 Financial Results", IMR "Q3 Result
# Presentation", TBN "First Quarter Results Presentation") and excluded all
# 51 meeting rows.
ASX_REPORT_INCLUDE = (
    r"appendix 4[def]",
    r"\bq[1-4]\b[^|]{0,30}(results?|report)",
    r"(first|second|third|fourth)[ -]quarter[^|]{0,30}(results?|report)",
    r"(half year|full year|half-year|full-year|fy\d{2}|1h|2h)[^|]{0,30}(results?|report)",
    r"financial results",
    r"\bresults?\b[^|]{0,25}(presentation|announcement)",
)
ASX_REPORT_EXCLUDE = (
    r"results? of (a |the )?(annual general )?meeting",
    r"\bagm\b", r"general meeting", r"\bmeeting\b",
    r"offer results", r"entitlement", r"assay", r"drilling",
    r"exploration results", r"remuneration report", r"voting result",
    r"poll result",
)
ASX_REPORT_RE = tuple(re.compile(p, re.I) for p in ASX_REPORT_INCLUDE)
ASX_NOISE_RE = tuple(re.compile(p, re.I) for p in ASX_REPORT_EXCLUDE)


def is_asx_earnings_headline(headline):
    """True when an ASX announcement headline is an EARNINGS REPORT."""
    h = headline or ""
    if any(e.search(h) for e in ASX_NOISE_RE):
        return False
    return any(i.search(h) for i in ASX_REPORT_RE)


def fetch_asx_announcements():
    """{ASX_CODE: [iso announcement dates]} for results-classified announcements."""
    r = _curl(["-A", "Mozilla/5.0", ASX_ANN_URL], timeout=30)
    body = r.stdout or ""
    if "<tr" not in body:
        health["asx_ann_errors"] += 1
        degrade("asx_announcements", "the ASX announcements feed did not answer")
        return {}
    hits = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
        if len(cells) < 4:
            continue
        code, date_s, headline = cells[0], cells[1], cells[3]
        if not code or not headline:
            continue
        if not is_asx_earnings_headline(headline):
            continue
        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", date_s)
        if not m:
            continue
        iso = "%s-%02d-%02d" % (m.group(3), int(m.group(2)), int(m.group(1)))
        hits.setdefault(code.upper(), [])
        if iso not in hits[code.upper()]:
            hits[code.upper()].append(iso)
    health["asx_ann_rows"] = sum(len(v) for v in hits.values())
    return hits


def cal_quarter_label(rec):
    """'Q3 2026' from the calendar's fiscalQuarterEnding ('Sep/2026')."""
    fq = rec.get("fiscal") or ""
    m = re.search(r"([A-Za-z]{3})[/\s-](\d{4})", fq)
    if not m:
        return "results"
    mon = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
           "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}.get(
        m.group(1).lower()[:3])
    if not mon:
        return "results"
    q = {1: "Q1", 2: "Q1", 3: "Q1", 4: "Q2", 5: "Q2", 6: "Q2",
         7: "Q3", 8: "Q3", 9: "Q3", 10: "Q4", 11: "Q4", 12: "Q4"}[mon]
    return f"{q} {m.group(2)}"


# --------------------------------------------------------------------- ET window
def premarket_window_utc(day):
    """(start_utc, end_utc) of the US pre-market window on an ET calendar day.

    04:00-09:30 ET, converted with zoneinfo, so the UTC bounds are 09:00-14:30
    in winter (EST, UTC-5) and 08:00-13:30 in summer (EDT, UTC-4). A hardcoded
    offset silently shifts the window by an hour for half the year.
    """
    start = datetime.datetime.combine(day, PREMARKET_OPEN_ET, tzinfo=ET)
    end = datetime.datetime.combine(day, PREMARKET_CLOSE_ET, tzinfo=ET)
    return (start.astimezone(UTC), end.astimezone(UTC))


def in_premarket_window(dt_et):
    """True when an ET datetime falls inside 04:00-09:30 ET."""
    t = dt_et.timetz().replace(tzinfo=None)
    return PREMARKET_OPEN_ET <= t < PREMARKET_CLOSE_ET


def select_premarket_bars(bars, now_et):
    """Keep the 1-minute bars stamped inside today's 04:00-09:30 ET window.

    bars: [(epoch, close)] oldest -> newest. Returns [(et_datetime, close)].
    The comparison is done in UTC against the DST-correct window bounds, so a
    bar at 09:15 ET IS inside the window (the pre-open auction print) and a bar
    at 03:50 ET is not.
    """
    start, end = premarket_window_utc(now_et.date())
    out = []
    for t, c in bars:
        if c is None:
            continue
        ts = datetime.datetime.fromtimestamp(t, UTC)
        if start <= ts < end:
            out.append((datetime.datetime.fromtimestamp(t, ET), c))
    return out


# --------------------------------------------------------------- session bars
def et_date(epoch):
    return datetime.datetime.fromtimestamp(epoch, ET).strftime("%Y-%m-%d")


def fire_delay_minutes(now_et, replay_date, nominal_hhmm):
    """How late this run is relative to its own scheduled fire, in minutes.

    None when the run is not a replay. The delay is measured against the
    session's OWN fire, not the wall clock, so a fire the platform blocked
    (the Token Plan window) is visible as a number the artifact can publish.
    """
    if not replay_date:
        return None
    try:
        fire = datetime.datetime.strptime(f"{replay_date} {nominal_hhmm}",
                                          "%Y-%m-%d %H:%M:%S").replace(tzinfo=ET)
    except Exception:
        return None
    return int((now_et - fire).total_seconds() // 60)


def fire_time_line(now_et, replay_date, nominal_hhmm):
    """The artifact's `- Fire time (ET):` line.

    A NORMAL fire prints the wall clock. A REPLAY - the scheduled fire was
    blocked (the platform's Token Plan window) and the routine ran hours later
    for the SAME session - prints the session's own scheduled fire AND the
    moment the replay actually ran, so the artifact can never be read as if it
    had been produced in the ordinary window. Measured 2026-11-20: the
    2026-11-19 settlement ran 785 minutes after its 12:15 ET fire, and a bare
    wall-clock stamp would have dated the artifact 2026-11-20 inside a
    2026-11-19 session.
    """
    stamp = now_et.strftime("%Y-%m-%d %H:%M:%S %a")
    mins = fire_delay_minutes(now_et, replay_date, nominal_hhmm)
    if mins is None:
        return f"- Fire time (ET): {stamp}"
    try:
        fire = datetime.datetime.strptime(f"{replay_date} {nominal_hhmm}",
                                          "%Y-%m-%d %H:%M:%S").replace(tzinfo=ET)
    except Exception:
        return f"- Fire time (ET): {stamp}"
    return (f"- Fire time (ET): {fire.strftime('%Y-%m-%d %H:%M:%S %a')} "
            f"(REPLAY - the scheduled fire was blocked by the platform's Token Plan "
            f"window; this run executed {stamp}, {mins} min after the fire)")


def degrade_blocked_fire(now_et, replay_date, nominal_hhmm, label):
    """Publish a BLOCKED fire as a degraded source.

    The house rule is that a platform stall counts in the reply's `errors:`
    even when the artifact is perfect, and that the artifact's
    `degraded_sources:` count INCLUDES the stall so the two stay equal. The
    pipeline is the only place that knows the delay, so it publishes it.
    """
    mins = fire_delay_minutes(now_et, replay_date, nominal_hhmm)
    if mins is None or mins <= 5:
        return None
    degrade("platform.fire_blocked",
            f"the scheduled {label} fire was blocked by the platform and this run "
            f"executed {mins} min after it")
    return mins


def resolve_session_bars(bars, live_session, now_et):
    """Resolve a symbol's session bars into the base the screener's move uses.

    bars: [(epoch, close)] daily, oldest -> newest, one bar per session.

    Returns a dict, or None when there is not enough history:

      last / last_date  the most recent bar. This is the price the screener's
                        `close` column carries - a settled session close for a
                        closed venue, an in-progress price for a live one.
      ref / ref_date    the bar IMMEDIATELY BEFORE `last`. This is the base the
                        screener's `change` is measured against, so it is the
                        reference close of the row.
      prior_close       the most recent COMPLETED session's close - the base an
                        extended-hours (pre-market) percentage is measured
                        against.
      avg_daily_move    the mean absolute close-to-close move (%) over the last
                        AVG_MOVE_WINDOW completed sessions.
      mode              "live" | "closed".

    WHY NO TIME-OF-DAY FILTER: Yahoo stamps a daily bar at the session open in
    the venue's local time, so the ET stamp of the SAME session moves by one
    hour across a DST boundary (a US bar: 09:30 ET summer, 10:30 ET winter; an
    ASX bar: 19:00 ET before the change, 18:00 ET after). Selecting bars by a
    modal time-of-day therefore keeps the OLDER bars and discards the NEWEST
    ones - which silently rolled the base back to the PRIOR-PRIOR session and
    dropped 88 of 130 rows on 2026-11-03 and 24 of 25 ASX rows on 2026-11-04.
    Selection here is by DATE and order, never by stamp.
    """
    if len(bars) < 2:
        return None
    last_t, last_c = bars[-1]
    ref_t, ref_c = bars[-2]
    last_date = et_date(last_t)
    is_live = bool(live_session) and last_date == now_et.strftime("%Y-%m-%d")
    completed = list(bars[:-1]) if is_live else list(bars)
    # The move of the session BEFORE the one the screener reports. For a closed
    # venue the reported session is completed[-1] and the one before it is
    # completed[-2]; for a live venue the reported session is the in-progress
    # bar and the last completed session is completed[-1].
    prev_move = None
    seq = completed if is_live else completed[:-1]
    if len(seq) >= 2 and seq[-2][1]:
        prev_move = (seq[-1][1] - seq[-2][1]) / seq[-2][1] * 100.0
    avg = None
    if len(completed) >= 3:
        window = completed[-AVG_MOVE_WINDOW:]
        moves = []
        for i in range(1, len(window)):
            prev, cur = window[i - 1][1], window[i][1]
            if prev:
                moves.append(abs(cur - prev) / prev * 100.0)
        if moves:
            avg = sum(moves) / len(moves)
    return {
        "last": last_c, "last_date": last_date,
        "ref": ref_c, "ref_date": et_date(ref_t),
        "prior_close": (ref_c if is_live else last_c),
        "prior_close_date": (et_date(ref_t) if is_live else last_date),
        "avg_daily_move": avg,
        "prev_move": prev_move,
        "mode": "live" if is_live else "closed",
        "n_completed": len(completed),
    }



# ------------------------------------------------------- session-date calendar
# The NYSE holidays are the only exchange calendar carried here, because the US
# reference close is the one that must never be older than the previous
# session. EU/UK/AU use the weekday rule (their holidays are not modelled -
# a row whose base crosses a local holiday is still published, because its
# base IS the immediately prior session of that venue).
NYSE_HOLIDAYS_2026 = {
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25",
    "2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26", "2026-12-25",
}


def _d(s):
    return datetime.datetime.strptime(s, "%Y-%m-%d").date()


def prior_session_date(date_str, venue="US"):
    """The session immediately before `date_str` for the venue, or None."""
    try:
        d = _d(date_str)
    except Exception:
        return None
    cur = d - datetime.timedelta(days=1)
    for _ in range(12):
        if cur.weekday() < 5:
            if venue != "US" or cur.isoformat() not in NYSE_HOLIDAYS_2026:
                return cur.isoformat()
        cur -= datetime.timedelta(days=1)
    return None


def stale_reference_date(row_ref, venue):
    """True when the row's reference close is older than the previous session.

    Two independent tests:
      * for the US - where the NYSE calendar is known and the bar's ET date IS
        the session date - the base must not be older than the previous session;
      * everywhere, the feed must not have skipped a session: a gap of more
        than 4 days between the base and the reported session means the base is
        not the immediately prior session (a weekend plus a holiday is 4 days).

    The calendar test is US-only on purpose. An ASX bar is dated by its
    session OPEN, which is 19:00 ET the previous day, so the base of the
    session that closed at 02:00 ET on D is dated D-2 - a weekday test would
    read every ASX row as stale and empty the AU table (it did exactly that
    on the first run of this change: 25 of 25 ASX rows dropped).
    """
    base = row_ref.get("ref_close_asof")
    sess = row_ref.get("session_asof")
    if not base or not sess:
        return False, "missing dates"
    if venue == "US":
        prev = prior_session_date(sess, venue)
        if prev and base < prev:
            return True, f"base {base} is older than the previous US session {prev}"

    try:
        gap = (_d(sess) - _d(base)).days
    except Exception:
        return False, "unparsable dates"
    if gap > 4:
        return True, f"the feed skipped a session (base {base} -> session {sess}, {gap} days)"
    if gap < 1:
        return True, f"the base ({base}) is not before the session ({sess})"
    return False, ""



def _valid_script(text):
    """True only for a body that really is this pipeline, at the v2 contract.

    A GitHub 403/404 body is NOT empty. The unauthenticated contents API
    returns one often from this egress IP (measured 2026-11-04: 8 of 20 calls
    were HTTP 403 "API rate limit exceeded for 47.253.4.207"), so saving that
    JSON as the script would break the run. Check the BODY, never the status.

    The CAPABILITY MARKER is required as well as SCRIPT_VERSION: an older but
    perfectly parseable copy of this file carries SCRIPT_VERSION and would
    otherwise pass, and a stale copy silently runs the OLD procedure — which
    is the exact failure this fleet's fetch ladder exists to prevent.
    """
    if not text or "SCRIPT_VERSION" not in text:
        return False
    if ARTIFACT_CONTRACT not in text:
        return False
    try:
        compile(text, "<remote>", "exec")
    except Exception:
        return False
    return True


def _ver_key(v):
    """Comparable key for a YYYY-MM-DD.N version string."""
    return tuple(int(x) for x in re.findall(r"\d+", v or "")) or (0,)


def _fetch_remote_script():
    """Return (text, source) for the current shared-repo copy of this script.

    Ordered by AUTHORITATIVENESS, not speed. Measured 2026-11-04 on a
    same-path modification: the contents API and the GitHub connector served the
    new bytes in 1s, raw.githubusercontent took 284s, and jsDelivr was still
    serving the OLD bytes after 8 minutes (it was 15h stale on a real file
    that day). The CDN copies are the LAST resort, not the default.
    """
    # 1. GitHub connector - authenticated, authoritative, not CDN-cached.
    try:
        args = json.dumps({"owner": API_OWNER, "repo": API_REPO,
                           "path": SCRIPT_PATH, "ref": "refs/heads/main"})
        r = subprocess.run(["mcode-tools", "connector", "call",
                            "connector__github__get_file_contents", "--args", args],
                           capture_output=True, text=True, timeout=90)
        if r.returncode == 0 and r.stdout.strip():
            blocks = json.loads(r.stdout)
            text = ""
            if isinstance(blocks, list):
                for blk in blocks:
                    if isinstance(blk, dict):
                        res = blk.get("resource") or {}
                        if isinstance(res, dict) and res.get("text"):
                            text = res["text"]
            if _valid_script(text):
                return text, "connector"
    except Exception:
        pass
    # 2. contents API with the sandbox token (5000/hr, not 60/hr).
    token = os.environ.get("GITHUB_TOKEN", "")
    if token:
        try:
            r = subprocess.run(["curl", "-sS", "-L", "--max-time", "30",
                                "-H", "Accept: application/vnd.github.raw",
                                "-H", "Authorization: Bearer " + token,
                                f"https://api.github.com/repos/{API_OWNER}/{API_REPO}/contents/{SCRIPT_PATH}?ref=main"],
                               capture_output=True, text=True, timeout=45)
            if _valid_script(r.stdout):
                return r.stdout, "api-token"
        except Exception:
            pass
    # 3. contents API without a token (often 403 from this egress IP).
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "30",
                            "-H", "Accept: application/vnd.github.raw",
                            f"https://api.github.com/repos/{API_OWNER}/{API_REPO}/contents/{SCRIPT_PATH}?ref=main"],
                           capture_output=True, text=True, timeout=45)
        if _valid_script(r.stdout):
            return r.stdout, "api"
    except Exception:
        pass
    # 4. CDN copies - last resort; they can serve stale bytes for minutes to hours.
    for ref in ("refs/heads/main", "main"):
        try:
            r = subprocess.run(["curl", "-sS", "-L", "--max-time", "30",
                                f"{RAW_REPO}/{ref}/{SCRIPT_PATH}"],
                               capture_output=True, text=True, timeout=45)
            if _valid_script(r.stdout):
                return r.stdout, "raw-" + ref
        except Exception:
            pass
    return None, None


def _self_heal():
    """Replace this file with the current shared-repo copy when it differs.

    The cron fetches the pipeline over HTTP and a CDN copy can serve stale
    bytes after a push (measured 2026-11-04: raw.githubusercontent was 284s
    behind on a same-path edit, jsDelivr 15h behind). A stale fetch silently
    undoes a fix, so the authoritative copy is fetched and compared
    BYTE-FOR-BYTE.

    The previous guard compared SCRIPT_VERSION first and returned early when the
    versions matched, which made the byte comparison unreachable - so a fix
    pushed WITHOUT a version bump never reached the fleet. Content is compared
    FIRST here. The version only decides whether the remote copy is NEWER (an
    older copy is never adopted). The repo is the source of truth, so an equal
    version with different content IS adopted - that is exactly the case the
    old guard dropped on the floor.
    """
    try:
        here = os.path.abspath(__file__)
        with open(here, "r") as fh:
            local = fh.read()
        remote, source = _fetch_remote_script()
        if not remote or remote == local:
            return
        rver_m = re.search(r'SCRIPT_VERSION\s*=\s*"([^"]+)"', remote)
        lver_m = re.search(r'SCRIPT_VERSION\s*=\s*"([^"]+)"', local)
        rver = rver_m.group(1) if rver_m else ""
        lver = lver_m.group(1) if lver_m else ""
        if lver and rver and _ver_key(rver) < _ver_key(lver):
            return                      # never downgrade to an older copy
        with open(here, "w") as fh:
            fh.write(remote)
        # The re-exec replaces this process, so the flag travels in the env.
        os.environ["_EARNINGS_SELF_HEALED"] = f"{lver or '?'}->{rver or '?'}|{source}"
        os.execv(sys.executable, [sys.executable, here] + sys.argv[1:])
    except Exception:
        return


# ----------------------------------------------------------------- HTTP helpers
def _curl(args, timeout=45):
    return subprocess.run(["curl", "-sS", "-m", str(timeout)] + args,
                          capture_output=True, text=True)


def _curl_status(args, timeout=45):
    """curl, returning (http_status, body).

    `-w` appends the status code on its own last line, so the caller can
    classify a response by what the server SAID rather than by guessing from
    the body. curl prints `000` when no HTTP response arrived at all (a DNS
    failure, a timeout), which reads as status 0 here.
    """
    r = _curl(args + ["-w", "\n%{http_code}"], timeout=timeout)
    out = r.stdout or ""
    body, _, code = out.rpartition("\n")
    try:
        return int(code.strip()), body
    except ValueError:
        # No status line at all (curl did not run): an unclassifiable answer.
        return 0, out


def scan(market, filters, rng=(0, 200), sort=None, cols=None):
    body = {"filter": filters, "options": {"lang": "en"}, "markets": ["america"],
            "symbols": {"query": {"types": []}, "tickers": []},
            "columns": cols or SCANNER_COLS,
            "sort": sort or {"sortBy": "change", "sortOrder": "desc"},
            "range": list(rng)}
    url = f"https://scanner.tradingview.com/{market}/scan"
    for attempt in range(SCAN_RETRIES):
        r = _curl(["-X", "POST", url, "-H", "Content-Type: application/json",
                   "-d", json.dumps(body)])
        health["scanner_calls"] += 1
        try:
            d = json.loads(r.stdout)
            if "data" in d:
                return d
        except Exception:
            pass
        health["scanner_errors"] += 1
        time.sleep(2 * (attempt + 1))
    return {"data": [], "totalCount": 0}


def scan_or_empty(market, filters, rng=(0, 200), sort=None):
    """scan(), except every pass but the EU/UK one is skipped in the settle pass.

    At 12:15 ET the US cash session is OPEN, so the screener's `close` and
    `change` for a US name are live intraday values. Publishing those as a
    session close would be a fabricated settled price - the settlement pass
    therefore runs the EU/UK passes only, and skips the US, ASX and APAC/Gulf
    passes (their rows belong to the 08:00 ET artifact).
    """
    if SETTLE_MODE and market not in EU_MARKETS:
        return {"data": [], "totalCount": 0}
    return scan(market, filters, rng, sort)


# ------------------------------------------------------------------ Yahoo layer
# Yahoo is the ONLY reference-close source, and the reference close is a hard
# gate: a row whose base cannot be resolved is dropped. So a Yahoo outage does
# not degrade the artifact, it EMPTIES it - and the weekly health check of
# 2026-11-15 (mcp-health/2026-W46.md) found both Yahoo surfaces answering 429
# to every request shape from one egress. Two defences follow.
#
# 1. CLASSIFY BY STATUS, NOT BY BODY. The old test looked for the text "429"
#    in the body. Yahoo's measured 429 bodies are `Too Many Requests` (18-19
#    bytes) and a 23-byte non-JSON body - neither contains "429" - so a real
#    rate limit was counted as `yahoo_errors` and `yahoo_429` could never fire.
#    Same lesson as the Nasdaq movers endpoint, which answers 200 with an error
#    body: never let one signal stand in for the other.
#
# 2. A CIRCUIT BREAKER. Without one, an egress-wide block costs 100-200 failing
#    calls (one per candidate row; the 2026-11-11..13 runs made 104-198) and
#    each of them keeps the rate limiter hot. After YAHOO_BREAKER_THRESHOLD
#    rate-limited answers IN A ROW, the scanner pauses once and retries; if
#    Yahoo is still refusing, the breaker LATCHES and no further Yahoo call is
#    made this run. "In a row" matters: any non-429 answer (a 200, or a 404 for
#    an unknown symbol) proves the egress still reaches Yahoo, so it resets the
#    count - a scattering of 429s on a healthy egress never trips it.
#
# The hard gate itself is NOT relaxed. A row that could not be verified is
# still dropped and counted, never published unverified; the breaker only
# makes the outage cheap, and the banner (reference_close_banner) makes it
# visible at the top of the artifact instead of as a thin table.
YAHOO_BREAKER_THRESHOLD = 5      # consecutive 429s before the one pause-and-retry
YAHOO_BREAKER_PAUSE_S = 30       # the pause; long enough to outlast a burst limit
yahoo_breaker = {
    "state": "closed",           # "closed" (calling Yahoo) | "latched" (stopped)
    "consecutive_429": 0,
    "retried": False,            # the single pause-and-retry has been spent
    "recovered": False,          # the retry got through and the breaker re-closed
    "latched_at_call": None,     # yahoo_calls when the breaker latched
    "skipped": 0,                # Yahoo calls NOT made because the breaker latched
}
YAHOO_LAST_STATUS = 0                # HTTP status of the last Yahoo call (0 = none made)
YAHOO_LAST_NAMES = []                # Yahoo's own name(s) for the symbol of the last call
YAHOO_LAST_BARS = -1                # daily bars the last answer carried (-1 = the fetch failed)
YAHOO_LAST_REASON = "unknown"        # "ok" | "missing" | "insufficient_history" | "unresolved"
COMPANY_SYMBOLS = {}                 # (market, company_key) -> {ticker spellings}


def classify_yahoo_response(status, body):
    """'ok' | 'rate_limited' | 'error' for one Yahoo answer.

    The status code decides. The body is consulted only as a fallback for a
    throttle page relayed under another status (a proxy or CDN in front of
    Yahoo can do that), and only for the phrase Yahoo actually sends. The old
    "429 in the body" test is gone on purpose: it never matched Yahoo's real
    throttle body, and it could match a JSON body carrying 429 as a price.
    """
    if status == 429:
        return "rate_limited"
    if "too many requests" in (body or "")[:200].lower():
        return "rate_limited"
    if status != 200 or not (body or "").strip():
        return "error"
    return "ok"


def _yahoo_latch():
    yahoo_breaker["state"] = "latched"
    yahoo_breaker["latched_at_call"] = health["yahoo_calls"]


def _yahoo_get(url, timeout):
    """GET one Yahoo URL through the circuit breaker. Returns the body or None.

    Every Yahoo call in this file goes through here, so the counts in source
    health (`yahoo_calls`, `yahoo_429`, `yahoo_errors`, the breaker line) are
    complete. A latched breaker returns None WITHOUT a network call; the caller
    treats that exactly like a failed fetch, so the row-level gate still drops
    and counts the row.
    """
    global YAHOO_LAST_STATUS
    br = yahoo_breaker
    if br["state"] == "latched":
        br["skipped"] += 1
        YAHOO_LAST_STATUS = 0          # no call was made - do not read an old status
        return None
    args = ["-A", "Mozilla/5.0", url]
    status, body = _curl_status(args, timeout)
    YAHOO_LAST_STATUS = status
    health["yahoo_calls"] += 1
    kind = classify_yahoo_response(status, body)
    if kind == "rate_limited":
        health["yahoo_429"] += 1
        br["consecutive_429"] += 1
        if br["consecutive_429"] < YAHOO_BREAKER_THRESHOLD:
            return None
        if br["retried"]:
            # The one pause-and-retry was already spent earlier in this run,
            # so a second run of 429s latches straight away rather than adding
            # another pause to every fire.
            _yahoo_latch()
            return None
        # The single pause-and-retry: a burst limit clears in seconds, an
        # egress block does not, and this tells them apart for one pause.
        br["retried"] = True
        time.sleep(YAHOO_BREAKER_PAUSE_S)
        status, body = _curl_status(args, timeout)
        health["yahoo_calls"] += 1
        kind = classify_yahoo_response(status, body)
        if kind == "rate_limited":
            health["yahoo_429"] += 1
            _yahoo_latch()
            return None
        br["recovered"] = True
        # fall through: the retry's answer is handled like any other answer
    YAHOO_LAST_STATUS = status        # the RETRY's status is the current answer
    br["consecutive_429"] = 0         # Yahoo answered: the egress reaches it
    if kind == "error":
        health["yahoo_errors"] += 1
        return None
    return body


def yahoo_breaker_line():
    """The source-health line for the Yahoo layer, breaker state included."""
    br = yahoo_breaker
    if br["state"] == "latched":
        state = (f"LATCHED at call {br['latched_at_call']} after "
                 f"{YAHOO_BREAKER_THRESHOLD} consecutive HTTP 429 answers"
                 f"{' and one retry after a ' + str(YAHOO_BREAKER_PAUSE_S) + 's pause' if br['retried'] else ''}"
                 f"; {br['skipped']} further Yahoo call(s) were not made")
    elif br["recovered"]:
        state = (f"closed (it tripped once, and the retry after a "
                 f"{YAHOO_BREAKER_PAUSE_S}s pause got through)")
    else:
        state = "closed"
    return (f"- yahoo_calls: {health['yahoo_calls']} | yahoo_429: {health['yahoo_429']} | "
            f"yahoo_errors: {health['yahoo_errors']} | yahoo_breaker: {state}")


def reference_close_unverifiable():
    """True when Yahoo's rate limit, not the tape, decided what was published.

    Two ways to get there:
      * the breaker LATCHED - every row after that point was dropped; or
      * EVERY Yahoo answer was a 429 without reaching the threshold. A small
        run (the 12:15 ET settle pass can have only a handful of rows) never
        makes YAHOO_BREAKER_THRESHOLD calls, so it never latches - yet not one
        reference close was verified. Found by the end-to-end harness on
        2026-11-15: a 3-row settle pass dropped all 3 rows and still said `ok`.
    """
    if yahoo_breaker["state"] == "latched":
        return True
    return health["yahoo_calls"] > 0 and health["yahoo_429"] == health["yahoo_calls"]


def reference_close_banner():
    """The lines that go at the TOP of the artifact when Yahoo blocked the run.

    Empty when Yahoo answered. When reference_close_unverifiable() is true,
    rows were dropped because their reference close could not be resolved, so
    a thin or empty table is a blocked source, not a quiet tape - and
    AGENTS.md puts a degraded data path near the top, not in source health at
    the bottom. It is a blockquote, not a `##` heading, so it cannot disturb
    the section order the artifact checker (tools/check_reaction_artifact.py)
    enforces.
    """
    if not reference_close_unverifiable():
        return []
    br = yahoo_breaker
    if br["state"] == "latched":
        retry = (f", and one retry after a {YAHOO_BREAKER_PAUSE_S}s pause,"
                 if br["retried"] else "")
        how = [f"> After {YAHOO_BREAKER_THRESHOLD} consecutive HTTP 429 answers{retry} the scanner",
               f"> stopped calling Yahoo at call {br['latched_at_call']} "
               f"({br['skipped']} call(s) not made)."]
    else:
        how = [f"> Every one of the {health['yahoo_calls']} Yahoo call(s) this run answered "
               f"HTTP 429 (too few",
               f"> calls to reach the breaker threshold of {YAHOO_BREAKER_THRESHOLD})."]
    return [
        "> **Reference close unverifiable for part of this run - Yahoo rate-limited the scanner.**",
        *how,
        f"> {health['rows_dropped_unresolved_ref']} row(s) were dropped because their reference",
        "> close could not be resolved; none was published unverified. The tables below",
        "> are therefore INCOMPLETE - read a thin or empty table as a blocked source, not",
        "> as a quiet tape.",
        "",
    ]


def record_yahoo_rate_limit():
    """Add the rate limit to the degraded sources, once, with the final counts.

    Called just before `degraded_sources` is rendered, so the detail carries
    the run's totals rather than the state at the first 429. The checker and
    the chat reply both count this entry (errors: == degraded_sources).
    """
    if health["yahoo_429"] <= 0:
        return
    br = yahoo_breaker
    tail = ("the breaker LATCHED and the remaining rows were dropped"
            if br["state"] == "latched" else
            "the breaker re-closed after one pause" if br["recovered"] else
            "below the breaker threshold")
    degrade("yahoo_chart_api.rate_limited",
            f"{health['yahoo_429']} of {health['yahoo_calls']} Yahoo calls answered "
            f"HTTP 429; {tail}")


def yahoo_daily_bars(symbol):
    """Yahoo daily chart bars for a symbol: [(epoch, close)] oldest -> newest.

    3 months of daily bars, which also gives the 20-session window the mean
    absolute daily move is computed over. None on any failure - a 429, an
    error status, a latched breaker or an unparseable body.

    THE NULL-CLOSE REPAIR (2026-11-20). Yahoo nulls the LAST daily bar's close
    once the venue's session has ENDED and before the next session opens.
    Measured 2026-11-20 at 01:08 ET: SOI.PA, CTEC.L, KEOC.ST and ATS.VI all
    carried a null Nov 19 close, while meta.regularMarketPrice held the settled
    close (109.25 / 268.20 / 5.86) and meta.regularMarketTime held that
    session's last tick. Dropping that bar left the series ONE SESSION SHORT:
    every reference close was one session stale, so the cross-check rejected 27
    of 29 EU rows as stale references - and the two survivors published a
    2026-11-18 `Session asof` inside a 2026-11-19 artifact, which is a
    fabricated session date. The repair grafts the settled price back onto the
    bar it belongs to, from the SAME response.

    The repair is deliberately narrow. It fires ONLY when the LAST bar's close
    is null AND meta.regularMarketTime falls on the SAME ET date as that bar
    (so a live or stale price can never be grafted onto a different session).
    Every normal path - a session in progress, a session closed and finalized,
    a halted name with no prints - is byte-identical to before.
    """
    global YAHOO_LAST_BARS
    body = _yahoo_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
                      "?interval=1d&range=3mo", timeout=25)
    if body is None:
        YAHOO_LAST_BARS = -1
        return None
    YAHOO_LAST_NAMES.clear()
    try:
        res = json.loads(body)["chart"]["result"][0]
        _meta = res.get("meta") or {}
        YAHOO_LAST_NAMES[:] = [str(_meta.get(k)) for k in ("longName", "shortName")
                               if _meta.get(k)]
        q = res["indicators"]["quote"][0]
        stamps = res.get("timestamp") or []
        closes = q.get("close") or []
        bars = [(t, c) for t, c in zip(stamps, closes) if c is not None]
        if stamps and closes and len(bars) < len(stamps) and closes[-1] is None:
            # A null close exists and it is the LAST bar. Repair it only when
            # Yahoo's own metadata says the session it belongs to just ended.
            last_t = stamps[-1]
            meta = res.get("meta") or {}
            price = meta.get("regularMarketPrice")
            rmt = meta.get("regularMarketTime")
            if price is not None and rmt is not None \
                    and et_date(rmt) == et_date(last_t):
                bars.append((rmt, float(price)))
        YAHOO_LAST_BARS = len(bars)
        return bars
    except Exception:
        health["yahoo_errors"] += 1
        YAHOO_LAST_BARS = -1
        return None


def yahoo_pct(symbol, live_session=False, now_et=None):
    """Independent daily % change from Yahoo, plus the reference close.

    Returns a dict {pct, last_close, ref_close, date, mode, avg_daily_move} or
    None. `ref_close` is the close the move is measured AGAINST - the number a
    stale screener row gets wrong. The cross-check validates that base rather
    than the price, because a live market legitimately moves between two
    snapshots.

    TWO Yahoo feed quirks are handled, both verified against the raw bars:

    1. ASX trailing LIVE-stamp bar. Yahoo's ASX feed appends a trailing bar
       stamped at a different time-of-day than the completed daily bars
       (2026-10-24: SRL.AX had 10 completed bars at 19:00 ET plus one at
       01:10 ET). The bar selection is by DATE and order - see
       resolve_session_bars - never by a modal time-of-day, which is what used
       to discard the newest sessions across a DST boundary.

    2. LIVE EU/UK session bar. On a weekday the EU/UK cash markets are
       mid-session at 08:00 ET, and Yahoo's daily feed carries an in-progress
       bar. The base is then the last COMPLETED session, not the bar before
       that. `live_session` must be set by the CALLER, not inferred from the
       data: an ASX feed's trailing live-stamp bar is also dated today in ET.
    """
    now_et = now_et or datetime.datetime.now(ET)
    bars = yahoo_daily_bars(symbol)
    if not bars:
        return None
    s = resolve_session_bars(bars, live_session, now_et)
    if s is None:
        return None
    pct = (s["last"] - s["ref"]) / s["ref"] * 100 if s["ref"] else None
    return {"pct": round(pct, 3) if pct is not None else None,
            "last_close": round(s["last"], 4),
            "ref_close": round(s["ref"], 4),
            "date": s["last_date"],
            "ref_date": s["ref_date"],
            "prior_close": round(s["prior_close"], 4),
            "prior_close_date": s["prior_close_date"],
            "avg_daily_move": round(s["avg_daily_move"], 3) if s["avg_daily_move"] else None,
            "prev_move": round(s["prev_move"], 3) if s["prev_move"] is not None else None,
            "mode": s["mode"]}


def yahoo_premarket(symbol, prior_close, now_et=None):
    """Independent US pre-market % for a ticker.

    Returns (pct, as_of_ET_time) or None. Uses the 1-minute chart with
    includePrePost, keeping only bars stamped inside today's 04:00-09:30 ET
    window. prior_close is the last COMPLETED session's close - the base the
    pre-market % is measured against.
    """
    if not prior_close:
        return None
    now_et = now_et or datetime.datetime.now(ET)
    # Through the breaker like every other Yahoo call: this check is advisory,
    # so a latched breaker simply leaves it `unavailable` - it is never a
    # reason to spend more calls against a rate limiter.
    body = _yahoo_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
                      "?interval=1m&range=1d&includePrePost=true", timeout=30)
    if body is None:
        return None
    try:
        res = json.loads(body)["chart"]["result"][0]
        if "timestamp" not in res:
            return None
        q = res["indicators"]["quote"][0]
        raw = list(zip(res["timestamp"], q["close"]))
        pre = select_premarket_bars(raw, now_et)
        if not pre:
            return None
        last_dt, last_c = pre[-1]
        return (round((last_c - prior_close) / prior_close * 100, 3),
                last_dt.strftime("%H:%M"))
    except Exception:
        health["yahoo_errors"] += 1
        return None



def cross_check(name, tv_pct, tv_close, suffix, region, live_session=False, venue="US",
                 description=None):
    """Resolve and validate one row's reference close.

    The screener's `change` and `close` are internally consistent, so the
    implied reference close (close / (1 + change/100)) can be compared with
    Yahoo's own reference close. A match proves the move was measured against
    the TRUE prior close. A mismatch means the row was measured against a
    STALE reference - a phantom move that must not be published.

    This is the HARD GATE. It runs BEFORE any table is built, and a row that
    fails it is dropped and COUNTED (rows_dropped_stale_ref) rather than
    silently filtered.

    The percentages themselves are NOT compared directly on live markets:
    Yahoo's bar is fetched seconds-to-minutes after the screener snapshot, so
    a fast-moving name drifts by design. The drift is recorded, not flagged.

    Returns the row's reference metadata, or None when the row must not be
    published.
    """
    sym = f"{name.replace(' ', '-').replace('_', '-')}{suffix}"
    y, used_sym, missing = resolve_reference_close(
        name, tv_close, sym, suffix, region, description, live_session)
    if y is None:
        health["cross_check"]["unverified"] += 1
        # The row cannot be published: its base is unverifiable. Count the drop HERE,
        # in the function that decides, so every pass counts it - the US headline,
        # US QUIET, EU and AU passes all drop a row whose cross_check returns None.
        health["rows_dropped_unresolved_ref"] += 1
        # The row is dropped either way - never published unverified - but a
        # STRUCTURAL gap (no symbol at all, or no prior session to measure
        # against) is an EXCLUSION, not a degraded source. Only a real fetch
        # failure counts as a degraded source.
        if YAHOO_LAST_REASON == "missing":
            exclude(sym, f"Yahoo has no such symbol and no other spelling of this "
                         f"company resolved ({', '.join(missing)}) - a PERMANENT "
                         f"mapping gap, not a source outage")
        elif YAHOO_LAST_REASON == "insufficient_history":
            exclude(sym, f"Yahoo carries no prior session for this symbol "
                         f"({YAHOO_LAST_BARS} daily bar(s) in the requested window) - "
                         f"there is no base to measure the move against")
        else:
            degrade("yahoo_chart_api.reference_close_unresolved",
                    f"{sym}: the reference close could not be resolved "
                    f"(Yahoo answered HTTP {YAHOO_LAST_STATUS})")
        return None
    if used_sym and used_sym != sym:
        health["cross_check_fallback_symbols"] += 1
    cc = health["cross_check"]
    drift = tv_pct - y["pct"]
    implied = ref_delta = None
    if tv_close and y["ref_close"]:
        implied = tv_close / (1 + tv_pct / 100.0)
        ref_delta = (implied - y["ref_close"]) / y["ref_close"] * 100
    meta = {"ref_close": y["ref_close"], "ref_close_source": "yahoo_chart_daily",
            "ref_close_asof": y["ref_date"], "session_asof": y["date"],
            "market": (region or "").strip().lower(),
            "prior_close": y["prior_close"], "prior_close_asof": y["prior_close_date"],
            "avg_daily_move": y["avg_daily_move"], "prev_move": y.get("prev_move"),
            "mode": y["mode"], "yahoo_pct": y["pct"], "drift": round(drift, 3)}
    if ref_delta is not None and abs(ref_delta) > REF_CLOSE_TOLERANCE_PCT:
        cc["stale"] += 1
        cc["mismatch"] += 1
        cc["mismatch_detail"].append(
            {"region": region, "symbol": sym, "tv": round(tv_pct, 3), "yahoo": y["pct"],
             "delta": round(drift, 3), "ref_delta_pct": round(ref_delta, 3),
             "tv_implied_ref": round(implied, 4), "yahoo_ref": y["ref_close"],
             "yahoo_date": y["date"], "yahoo_ref_date": y["ref_date"],
             "verdict": "stale_reference"})
        health["rows_dropped_stale_ref"] += 1
        return None
    stale, why = stale_reference_date(meta, venue)
    if stale:
        cc["stale"] += 1
        cc["mismatch"] += 1
        cc["mismatch_detail"].append(
            {"region": region, "symbol": sym, "tv": round(tv_pct, 3), "yahoo": y["pct"],
             "delta": round(drift, 3), "ref_delta_pct": None,
             "tv_implied_ref": round(implied, 4) if implied else None,
             "yahoo_ref": y["ref_close"], "yahoo_date": y["date"],
             "yahoo_ref_date": y["ref_date"], "verdict": "stale_reference_date",
             "why": why})
        health["rows_dropped_stale_ref"] += 1
        return None
    cc["agree"] += 1
    cc["drift"].append(round(drift, 3))
    cc["by_mode"][y["mode"]] = cc["by_mode"].get(y["mode"], 0) + 1
    return meta


# ------------------------------------------------------------- US line index
LEGAL_SUFFIXES = {
    "inc", "incorporated", "ltd", "limited", "nv", "ag", "sa", "ab", "asa", "oy", "plc",
    "co", "company", "corp", "corporation", "group", "holdings", "holding", "se", "kg",
    "spa", "as", "aps", "is", "ir", "bv", "pty", "gmbh", "sarl", "sl", "kk", "aas", "noh",
}
NAME_NOISE = {
    "new", "york", "registry", "shares", "share", "ordinary", "american", "depositary",
    "receipts", "adr", "sponsored", "unsponsored", "class", "each", "representing", "one",
    "of", "the", "and", "n", "v", "common", "stock", "unit", "units", "per", "a", "b", "c",
}


def name_tokens(name):
    """Normalized token set for a company name.

    Strips legal-form suffixes and ADR descriptors ("- New York Registry Shares")
    so a foreign issuer and its US line reduce to the same token set.
    """
    s = (name or "").lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return {t for t in s.split() if t not in LEGAL_SUFFIXES and t not in NAME_NOISE}


def build_us_line_index():
    """Index of US-listed lines for the foreign issuers this routine publishes.

    Two america-scanner calls (type=stock and type=dr) filtered to the 18 home
    countries the foreign tables draw from -> ~2k lines. BOTH types are needed:
    TradingView types most ADRs as `dr` but files others (TotalEnergies NYSE:
    `stock`), and a dr-only index silently reports "no US line" for a name a US
    trader can buy.

    Returns a list of (ticker, exchange, country, token_set).
    """
    idx = []
    for t in ("stock", "dr"):
        d = scan("america",
                 [{"left": "type", "operation": "equal", "right": t},
                  {"left": "country", "operation": "in_range", "right": FOREIGN_HOME_COUNTRIES}],
                 rng=(0, 3000), sort={"sortBy": "name", "sortOrder": "asc"},
                 cols=["name", "description", "exchange", "country"])
        for row in d.get("data", []):
            nm, desc, ex, country = row["d"][0], row["d"][1], row["d"][2], row["d"][3]
            toks = name_tokens(desc or nm)
            if toks:
                idx.append((nm, ex, country, toks, t))
    health["us_line_index_ok"] = bool(idx)
    if not idx:
        degrade("tradingview_scanner.us_line_index",
                "the US-line index returned no rows; us_tradeable falls back to 'unknown'")
    return idx


def match_us_line(name, country, index):
    """The US line for a foreign issuer, as (ticker, exchange), or None.

    Token-set containment in either direction, preferring a candidate from the
    same issuer country and then the one with the most shared tokens. A real
    exchange listing beats an OTC line at equal score.
    """
    t = name_tokens(name)
    if not t or not index:
        return None
    best = None
    for nm, ex, ct, kt, kind in index:
        if not (t <= kt or kt <= t):
            continue
        score = len(t & kt)
        same_country = 1 if (country and ct and ct == country) else 0
        listed = 1 if ex not in ("OTC", "PINK", "OTCBB", "GREY") else 0
        rank = (same_country, listed, score)
        if best is None or rank > best[0]:
            best = (rank, nm, ex, kind)
    return (best[1], best[2], best[3]) if best else None



def g(d, key):
    return d[IDX[key]]


def epoch_date(e):
    if not e:
        return None
    return datetime.datetime.fromtimestamp(e, ET).strftime("%Y-%m-%d")


def next_earn_rank(row):
    """Rank a candidate for a catalyst lookup: DUE TO REPORT soonest first.

    The screener's LAST-report date lags badly - on 2026-11-05 it read
    2025-02-13 for a name that reported the previous day, and 2026-08-06 for
    a name that reported that morning - so "last earnings within 7 days" is
    not a usable earnings test on a foreign row. The NEXT-report date is the
    reliable half of the field, so it drives the lookup order; the size of the
    move breaks the tie.
    """
    d = row["d"]
    nxt = g(d, "earnings_release_next_date")
    days = None
    if nxt:
        try:
            days = (datetime.datetime.fromtimestamp(float(nxt), ET).date()
                    - NOW_ET.date()).days
        except Exception:
            days = None
    due = 0 if (days is not None and -1 <= days <= EARNINGS_DUE_WINDOW_DAYS) else 1
    return (due, days if days is not None else 9999, -abs(g(d, "change")))


TYPE = {"left": "type", "operation": "equal", "right": "stock"}


def flist(*pairs):
    out = [TYPE]
    for left, op, right in pairs:
        out.append({"left": left, "operation": op, "right": right})
    return out


def cap_per_market(rows, cap):
    """Keep at most `cap` rows per market, preserving the incoming order.

    Returns (kept_rows, {market: rows_kept}). The per-market count is
    published in source health so the reader can see how thin the coverage
    really is - the EU/UK table was 28% Sweden over nine runs while Belgium
    and Greece never appeared once.
    """
    seen = {}
    out = []
    for r in rows:
        m = r.get("market", "?")
        if seen.get(m, 0) >= cap:
            continue
        seen[m] = seen.get(m, 0) + 1
        out.append(r)
    return out, seen


# ------------------------------------------------------- company identity
#
# A TICKER IS NOT A COMPANY, AND A VENUE'S OWN TICKER IS NOT YAHOO'S SYMBOL.
#
# TradingView lists one security under a DIFFERENT ticker on different venues
# of the same market: Schaeffler AG is `SHA0` on XETR/FWB/HAM/DUS/SWB/MUN/HAN
# but `SHA` on GETTEX. Yahoo spells that security ONE way - `SHA0.DE` - and
# `SHA.DE` does not exist (HTTP 404 "symbol may be delisted").
#
# The secondary venue's quote is also NOT the official close: it implies a
# different reference base, and only the primary venue's row survives the
# 0.5% reference-close tolerance (measured 2026-12-01 - see the module
# header of the patch that introduced this block).
PRIMARY_VENUE = {
    "uk": "LSE", "germany": "XETR", "france": "EURONEXT",
    "netherlands": "EURONEXT", "belgium": "EURONEXT", "portugal": "EURONEXT",
    "ireland": "EURONEXT", "italy": "MIL", "switzerland": "SIX",
    "spain": "BME", "sweden": "OMXSTO", "norway": "OSL", "denmark": "OMXCOP",
    "finland": "OMXHEX", "poland": "GPW", "austria": "VIE", "greece": "ATHEX",
}
# Two venues of the same company can print this far apart and still be the
# same security; beyond this they are not the same instrument.
VENUE_PRICE_BAND_PCT = 5.0
# A fallback symbol must price the SAME instrument, so its close has to match
# the row's own close closely. Two spellings of one security do; a different
# share class of the same company does not - and without this guard a
# GOOGL row could be bound to GOOG's Yahoo data (same company, different
# instrument, different price).
SYMBOL_FALLBACK_PRICE_BAND_PCT = 2.0
LEGAL_FORMS = {
    "AG", "SA", "NV", "PLC", "LTD", "LIMITED", "INC", "CORP", "CORPORATION",
    "SE", "ASA", "AB", "OY", "AS", "BV", "KG", "CO", "GMBH", "GROUP",
    "HOLDING", "HOLDINGS", "PUBLIC", "COMPANY", "AKTIENGESELLSCHAFT",
    "AKTIEBOLAGET", "THE", "AND", "A", "S",
}


def company_key(description):
    """Normalised COMPANY identity from a screener `description`.

    Legal-form words are dropped so "Siemens Energy AG" and "Siemens Energy"
    are one company; what is left is what identifies the issuer.
    """
    s = re.sub(r"[^A-Z0-9]+", " ", (description or "").upper()).strip()
    toks = [t for t in s.split() if t and t not in LEGAL_FORMS]
    return " ".join(toks) if toks else s


def same_company(yahoo_names, description):
    """True when Yahoo's own name(s) for a symbol are the SAME company.

    Used ONLY to validate a FALLBACK symbol: the primary symbol keeps the
    pipeline's historical behaviour, so a new rule can never drop a row that
    publishes today. A token-subset test is used because Yahoo spells some
    issuers differently ("Bayer Aktiengesellschaft" for "Bayer AG").
    """
    want = set(company_key(description).split())
    if not want:
        return True                       # nothing to compare against
    for nm in (yahoo_names or []):
        got = set(company_key(nm).split())
        if got and (want <= got or got <= want):
            return True
    return False


def prefer_primary_venue(rows, market, primary=None):
    """Keep ONE row per COMPANY, preferring the market's PRIMARY venue.

    `rows` is a list of {"market", "suffix", "d"} dicts - the EU pool's shape.
    Rows are grouped by (company, market_cap_basic, currency): TradingView
    replicates ONE company-level cap across all of that company's venue rows,
    so an equal description AND an equal cap is one security quoted twice. A
    currency check and a price band (closes within VENUE_PRICE_BAND_PCT) keep
    two unrelated companies that share a description apart.

    Inside a group the PRIMARY venue's row wins - it is the official print and
    the only one whose implied base matches the venue's prior close. If the
    group holds no primary-venue row nothing is dropped: a rule that guesses
    is worse than a rule that leaves the row alone.

    Returns (kept_rows, dropped_count).
    """
    primary = primary or PRIMARY_VENUE.get(market)
    groups = {}
    for i, r in enumerate(rows):
        v = r["d"]
        key = (company_key(g(v, "description")), g(v, "market_cap_basic"),
               g(v, "currency"))
        if not key[0] or key[1] is None:
            continue
        groups.setdefault(key, []).append(i)
    drop = set()
    for _key, idxs in groups.items():
        if len(idxs) < 2:
            continue
        if len({g(rows[i]["d"], "exchange") for i in idxs}) < 2:
            continue                       # one venue: not a venue duplicate
        closes = [g(rows[i]["d"], "close") for i in idxs]
        if any(c is None for c in closes):
            continue
        hi = max(closes)
        band = [i for i, c in zip(idxs, closes)
                if hi and abs(c - hi) / hi * 100 <= VENUE_PRICE_BAND_PCT]
        prim = [i for i in band if g(rows[i]["d"], "exchange") == primary]
        if not prim:
            continue                       # no official print in the group
        prim.sort(key=lambda i: (-(g(rows[i]["d"], "volume") or 0),
                                 -abs(g(rows[i]["d"], "change") or 0)))
        keeper = prim[0]
        for i in band:
            if i != keeper:
                drop.add(i)
    return [r for i, r in enumerate(rows) if i not in drop], len(drop)


def company_symbol_alternatives(name, region, description, tv_close=None):
    """The OTHER ticker spellings TradingView gives this company.

    Only a spelling whose OWN close is within SYMBOL_FALLBACK_PRICE_BAND_PCT
    of this row's close is offered: two spellings of one security quote the
    same instrument, a different share class of the same company does not.
    That is what keeps a fallback from binding a row to another instrument.
    """
    if not description:
        return []
    names = COMPANY_SYMBOLS.get((region, company_key(description))) or {}
    out = []
    for n, c in names.items():
        if str(n) == str(name):
            continue
        if tv_close and c:
            if abs(c - tv_close) / tv_close * 100 > SYMBOL_FALLBACK_PRICE_BAND_PCT:
                continue
        out.append(str(n))
    return sorted(out)


def build_company_index():
    """Map every COMPANY to the ticker spellings TradingView gives it.

    Built from the pools this run has already collected, so it costs no extra
    network call. A company quoted on several venues under several tickers
    appears here under all of them, which is what lets the reference-close
    gate fall back from a spelling Yahoo does not carry.
    """
    idx = {}

    def add(market, name, desc, close=None):
        if not name or not desc:
            return
        idx.setdefault((market, company_key(desc)), {})[str(name).strip()] = close

    for r in eu_rows:
        d = r["d"]
        add(r.get("market"), g(d, "name"), g(d, "description"), g(d, "close"))
    for r in au:
        d = r["d"]
        add("AU", g(d, "name"), g(d, "description"), g(d, "close"))
    for r in apac:
        d = r["d"]
        add(r.get("market"), g(d, "name"), g(d, "description"), g(d, "close"))
    for _sym, c in us.items():
        add("US", c.get("name"), c.get("desc"), c.get("close"))
    return idx


def resolve_reference_close(name, tv_close, sym, suffix, region, description,
                            live_session):
    """Resolve one row's reference close, with a FALLBACK for a missing symbol.

    Returns (meta, symbol_used, missing_symbols).

    The PRIMARY symbol behaves exactly as it always has. Only when Yahoo says
    the symbol does not exist (HTTP 404) are the company's OTHER ticker
    spellings tried - TradingView lists one security under a different ticker
    on different venues (Schaeffler AG is `SHA0` on XETR and `SHA` on GETTEX)
    while Yahoo carries one spelling only (`SHA0.DE`; `SHA.DE` does not
    exist). A fallback is accepted only when Yahoo's OWN name for it is the
    same company, so a fallback can never bind a row to a different issuer.

    The fallback costs extra Yahoo calls, so it runs only on a 404: a transient
    failure is not retried under another spelling, because that would multiply
    the very calls that are already failing.
    """
    global YAHOO_LAST_REASON
    y = yahoo_pct(sym, live_session=live_session, now_et=NOW_ET)
    if y is not None:
        YAHOO_LAST_REASON = "ok"
        return y, sym, []
    bars_seen = YAHOO_LAST_BARS
    missing = [sym] if YAHOO_LAST_STATUS == 404 else []
    if not missing:
        # Not a 404: the symbol may exist but its BASE could not be derived. A
        # 200 that carried fewer than two daily bars is a STRUCTURAL gap - there
        # is no prior session on this feed to measure against - so it is an
        # EXCLUSION, not an outage. (SERN.L returns exactly one bar at 3mo, 6mo,
        # 1y, 2y AND 5y: a gap in Yahoo's history for that symbol, not a
        # transient failure a retry would fix.)
        YAHOO_LAST_REASON = ("insufficient_history" if 0 <= bars_seen < 2
                             else "unresolved")
        return None, None, []
    for alt in company_symbol_alternatives(name, region, description, tv_close):
        cand = f"{alt.replace(' ', '-').replace('_', '-')}{suffix}"
        if cand == sym or cand in missing:
            continue
        y2 = yahoo_pct(cand, live_session=live_session, now_et=NOW_ET)
        if y2 is None:
            missing.append(cand)
            if YAHOO_LAST_STATUS != 404:
                break
            continue
        if not same_company(YAHOO_LAST_NAMES, description):
            missing.append(cand)
            continue
        # The resolved symbol must price the SAME instrument as this row.
        if tv_close and y2.get("last_close"):
            drift = abs(y2["last_close"] - tv_close) / tv_close * 100
            if drift > SYMBOL_FALLBACK_PRICE_BAND_PCT:
                missing.append(cand)
                continue
        return y2, cand, missing
    YAHOO_LAST_REASON = "missing"
    return None, None, missing



# --------------------------------------------------------------- catalyst merge
# The catalyst rides in the row's last column. The catalog file is READ and
# MERGED by ticker AND region; there is no separate `## Catalysts` section, so
# a name can never appear twice in the markdown.
def parse_catalyst_file(path):
    """Parse /workspace/catalog/catalysts/<date>.md -> (mapping, note)."""
    mapping, note = {}, ""
    if not os.path.exists(path):
        return mapping, note
    with open(path) as fh:
        for line in fh.read().splitlines():
            s = line.strip()
            if s.startswith("|"):
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", s)]
                # A markdown row starts with a pipe, so the FIRST split cell is
                # always empty ("", "SEZL", "US", "...", "Y", ""). The old
                # guard dropped every such row on its empty first cell, so the
                # catalyst merge NEVER ran and every published row carried
                # "pending catalyst lookup" - the agent's researched catalysts
                # were silently discarded on every fire. Strip the leading
                # empty cell before reading the ticker.
                if cells and cells[0] == "":
                    cells = cells[1:]
                if len(cells) < 4:
                    continue
                if cells[0].lower() in ("ticker", "") or set(cells[0]) <= set("-: "):
                    continue
                # An UNFILLED skeleton row (the pipeline writes one when the
                # file is missing) has an empty catalyst cell: it is not a
                # research result, so it must fall through to the honest
                # placeholder instead of publishing an empty cell.
                if not cells[2]:
                    continue
                # A TICKER IS NOT A COMPANY. The same three letters can be two
                # different companies on two venues (DMP on XETR is a German
                # mortgage bank in EUR; DMP on ASX is an AU consumer name in
                # AUD). The catalog carries a `Region` column, so the mapping
                # holds a LIST of entries per ticker and the region decides
                # which entry a given row may use. Keying on the ticker alone
                # published one company's catalyst on another's row.
                # The FIFTH column is the REPORT DATE the research read off
                # the issuer's own release - the SAME page the headline came
                # from, so it costs no extra lookup - and it is the only source
                # that is right for a same-morning reporter. The screener's
                # field lags (2026-11-12: NBIS carried the previous quarter).
                rdate = ""
                if len(cells) > 4:
                    _cand = cells[4].strip()
                    if re.match(r"^\d{4}-\d{2}-\d{2}$", _cand) and _cand <= RUN_DATE:
                        rdate = _cand
                mapping.setdefault(cells[0], []).append(
                    {"catalyst": cells[2],
                     "earn": cells[3] if cells[3] else "—",
                     "rdate": rdate,
                     # THE GUIDANCE CHANGE the name was moved by, read off the
                     # catalyst cell the agent researched. The pair is the
                     # midpoints; the delta and the ratio are derived from them.
                     "guid": parse_guidance_pairs(cells[2]),
                     "region": (cells[1] if len(cells) > 1 else "") or ""})
            elif s and not note and not s.startswith("#"):
                note = s
    return mapping, note


# Region labels the catalog may carry, and the row-regions they stand for.
# The morning run writes its own Region cells, so an alias must still match:
# a strict string compare would silently drop a researched catalyst whose
# region was labelled "Europe" instead of "EU". The aliases are deliberately
# REGION-scoped - they never make one region's ticker usable in another.
# "UK" belongs to the EU group because the EU/UK table publishes the UK rows.
_REGION_ALIASES = {
    "US": {"US", "USA", "UNITED STATES", "AMERICA"},
    "EU": {"EU", "EUROPE", "EU/UK", "EUROPEAN", "EU & UK", "UK"},
    "AU": {"AU", "ASX", "AUSTRALIA", "AUSTRALIAN"},
    "APAC/GULF": {"APAC", "APAC/GULF", "APAC & GULF", "APAC/GULF/MEA", "GULF",
                  "ASIA-PACIFIC", "ASIA PACIFIC"},
}


def _region_norm(label):
    """Case, `-`, `_` and `/` folded to one spelling: "EU/UK" -> "EU UK"."""
    s = (label or "").strip().upper()
    for ch in "-_/":
        s = s.replace(ch, " ")
    return " ".join(s.split())


# The alias table, NORMALISED THE SAME WAY as the labels it is matched against.
# THE 2026-11-15 FIX: _same_region normalised both labels ("/" -> " ") but then
# looked them up in the RAW alias sets, which still held the slashed spellings.
# So "EU/UK" became "EU UK" and matched nothing, and every APAC row - whose own
# label "APAC/Gulf" normalises to "APAC GULF" - matched only an identical cell:
# a catalog row labelled "APAC", "Gulf" or "Asia-Pacific" was silently replaced
# by the "no catalyst lookup" placeholder. Normalising the table once, here,
# makes the two sides comparable by construction.
_REGION_GROUP_OF = {_region_norm(a): canon
                    for canon, aliases in _REGION_ALIASES.items()
                    for a in aliases | {canon}}


def _same_region(catalog_region, row_region):
    """True when a catalog Region cell denotes the row's own region.

    Both labels are normalised (case, spaces, punctuation) and mapped to their
    alias GROUP, so "Europe" and "EU/UK" match the EU rows and "ASX" matches
    the AU rows - but an AU row never matches an EU label. A label outside the
    alias table matches only an identical label, never by guesswork. An empty
    catalog cell matches nothing (catalyst_cell handles the region-less
    catalog separately).
    """
    cr, rr = _region_norm(catalog_region), _region_norm(row_region)
    if not cr:
        return False
    if cr == rr:
        return True
    cg, rg = _REGION_GROUP_OF.get(cr), _REGION_GROUP_OF.get(rr)
    return cg is not None and cg == rg


# Markers that mean the catalyst was NOT researched. A row carrying one of
# these has no evidence, so it must not carry a verdict.
NO_RESEARCH_MARKERS = ("no catalyst lookup", "pending catalyst lookup",
                       "not performed", "outside the per-run budget",
                       "lookup not performed", "no lookup performed",
                       "no headline lookup")   # the calendar event cell (2026-11-15)


def verdict_for(catalyst_text, flag):
    """Y / N / em-dash, decided by whether the catalyst was actually researched."""
    low = (catalyst_text or "").lower()
    if any(m in low for m in NO_RESEARCH_MARKERS):
        return "—"
    return flag if flag in ("Y", "N") else "—"


def catalog_entry(name, region=None):
    """The catalog entry a row may use, or None.

    ONE selection rule, shared by the catalyst cell and the published
    earnings date, so the two can never disagree about which company a
    catalog row is about. A ticker is not a company: DMP on XETR is a German
    mortgage bank and DMP on ASX is an AU consumer name, so a row may only
    use an entry from its OWN region.
    """
    entries = catalysts.get(name)
    if entries is None:
        for k, v in catalysts.items():
            if k.upper() == (name or "").upper():
                entries = v
                break
    if not entries:
        return None
    if region:
        for e in entries:
            if _same_region(e["region"], region):
                return e
        # A catalog with NO Region cells at all predates the region column,
        # so its entry is still the only research there is.
        if not any(e["region"].strip() for e in entries):
            return entries[0]
        # Otherwise the ticker is in the catalog only under ANOTHER region: a
        # different company. Its catalyst must not be published here.
        return None
    return entries[0]


_ED_SEEN = {}
ED_ROWS = {}          # market -> [(date_or_None, source)] for the quality table


def earnings_date_for(name, region=None, er_epoch=None, market=None):
    """The date of the name's LAST report, best source first.

    1. the RESEARCHED date from the catalyst catalog - the agent read it off
       the issuer's own release while fetching the headline, so it costs no
       extra lookup, and it is the only source that is right for a
       same-morning reporter;
    2. the bulk earnings calendar (US);
    3. the ASX announcements feed (AU);
    4. the screener's `earnings_release_date` - the fallback, and the one
       that lags (2026-11-12: NBIS published "2026-08-12 (92d ago)" although
       it had reported pre-open that day; MEKO, NORBT and FG carried July and
       August dates on the morning they all reported).

    THE BULK FEEDS ARE GATED BY REGION (2026-11-16). They used to be consulted
    for EVERY row, so a European row could inherit an Australian company's
    report date, and an EU row could inherit a US one. Measured on the
    2026-11-16 settlement pass: PLT (Oslo, the #2 mover at +12.16%) published
    "Last earnings 2026-11-16 (0d ago)" because an ASX-listed company that
    happens to share the ticker PLT reported that morning - its own screener
    field said 2026-08-06. A TICKER IS NOT A COMPANY. The calendar is the US
    feed and the ASX feed is the AU feed, so each is now consulted only for a
    row in its own market; every other region falls through to the screener's
    own field (or the researched catalog entry, which is already
    region-matched).
    """
    e = catalog_entry(name, region)
    if e is not None and e.get("rdate"):
        src, last = "catalog", e["rdate"]
    else:
        _reg = (region or "").strip().upper()
        rec = CAL.get((name or "").strip().upper())
        if _reg == "US" and rec and rec["date"] <= RUN_DATE:
            src, last = "calendar", rec["date"]
        else:
            au = ASX_ANN.get((name or "").strip().upper())
            if _reg == "AU" and au:
                src, last = "asx", sorted(au)[-1]
            else:
                src, last = "screener", epoch_date(er_epoch)
    key = ((name or "").strip().upper(), region or "")
    if key not in _ED_SEEN:
        _ED_SEEN[key] = src
        health["earnings_date_sources"][src] += 1
        ED_ROWS.setdefault((market or region or "US").strip().lower(),
                           []).append((last, src))
    return last, src


def earnings_date_quality():
    """Per-market earnings-date quality: rows, rows with NO date, the median age
    of the published date, and the rows within 7 and 30 days.

    THE POINT: a reader must be able to see how good the input is per market
    instead of trusting it. Measured on the 2026-11-12 artifact: india,
    indonesia and ksa published NO date at all, while uk, switzerland,
    denmark and thailand were fresh - so the defect is per-market, not
    "foreign = bad", and only the table says so.
    """
    scan = NOW_ET.date()
    out = []
    for mkt in sorted(ED_ROWS):
        rows = ED_ROWS[mkt]
        ages = []
        nodate = 0
        for d, _src in rows:
            if not d:
                nodate += 1
                continue
            try:
                dd = datetime.datetime.strptime(d, "%Y-%m-%d").date()
            except Exception:
                nodate += 1
                continue
            ages.append(max(0, (scan - dd).days))
        ages.sort()
        med = ages[len(ages) // 2] if ages else None
        out.append((mkt, len(rows), nodate, med,
                    sum(1 for a in ages if a <= 7),
                    sum(1 for a in ages if a <= 30)))
    return out


def catalyst_cell(name, region=None):
    """The catalyst for a row: from the catalog file, the bulk calendar, or an
    honest placeholder.

    The verdict follows the RESEARCH, never the other way round. A row whose
    catalyst cell says the lookup was not performed carries NO verdict: the
    2026-11-05 EU run published "N" (not earnings-driven) beside the note
    "catalyst lookup not performed", which is a false verdict on 10% of that
    run's researched EU rows. A researched row that found nothing ("no fresh
    catalyst found") IS a verdict and keeps its N.

    WHY THE REGION (2026-11-12). The merge used to key on the TICKER ALONE, so
    a ticker that exists on two venues inherited whichever entry the catalog
    held - measured on the 2026-11-12 settlement run: the XETR row for DMP
    (a German mortgage bank) published the ASX DMP's AGM catalyst verbatim
    (an AU consumer name, AUD, FY26, same-store sales), 1 row of 30. A row may
    now only use a catalog entry from its OWN region; a ticker that is only in
    the catalog under another region is a DIFFERENT company, so its entry is
    skipped and the row falls through to the calendar cell or the placeholder.

    (2026-11-15: the pipeline-2026-11-15.1/.2 commits were built on a copy of
    this file from BEFORE that fix and reverted it - ticker-only keys again -
    while adding the calendar cell. Both are kept here: the region decides
    which catalog entry a row may use, and the calendar cell is the US
    fallback.)

    THE CALENDAR CELL (US rows only - the Nasdaq calendar reaches no other
    market): a US row nobody searched gets the bulk earnings calendar's EVENT
    line, which states a fact (a report is dated on this day) and says plainly
    that no headline was looked up, so it carries no verdict either.

    Reads the run state `catalysts` (the parsed catalog), `TARGET_SET` (the
    names inside this run's lookup budget) and, through cal_event_cell, `CAL`.
    """
    e = catalog_entry(name, region)
    if e is not None:
        return e["catalyst"], verdict_for(e["catalyst"], e["earn"])
    cell = cal_event_cell(name) if region == "US" else None
    if cell:
        return cell, "—"
    if name in TARGET_SET:
        return "pending catalyst lookup", "—"
    return "no catalyst lookup (outside the per-run budget)", "—"


# ------------------------------------------------- bulk calendar lookups (US)
# Upstream's 2026-11-15 bulk-calendar helpers (pipeline 2026-11-15.1/.2),
# moved here unchanged so catalyst_cell's US calendar cell is testable.
def cal_rec(name):
    return CAL.get((name or "").strip().upper())


def cal_last_date(name):
    """The name's LAST report date per the calendar, or None."""
    rec = cal_rec(name)
    return rec["date"] if rec else None


# The screener's own earnings fields, one entry per US row, for the fallback
# that runs when the bulk calendar does not answer. Populated by the US merge.
US_ER_FALLBACK = {}


def screener_earn_dates(c):
    """The screener's OWN earnings fields for a row: (last_report, next_report).

    Both are YYYY-MM-DD strings, or None when the field is empty. The
    LAST-report field lags badly - the fleet's own note has it reading
    2025-02-13 for a name that reported the previous day - so it is a SCREEN,
    never a verdict. The NEXT-report field is the reliable half of the same
    pair, and it is what the US catalyst budget falls back on when the bulk
    calendar is unreachable.
    """
    if not isinstance(c, dict):
        return None, None
    try:
        return epoch_date(c.get("er")), epoch_date(c.get("ern"))
    except (TypeError, ValueError, OSError, OverflowError):
        # A malformed epoch (a string, a nonsense number) must degrade ONE
        # row, not kill the run: this is called for every US row before a
        # single table is built.
        return None, None


def event_freshness(c):
    """How fresh this row's earnings event is.

    0  the report is dated on the SCAN DATE - it is hours old, and it is the
       only thing that can explain today's pre-market gap;
    1  the report is dated on the PREVIOUS session - the reaction may already
       be in yesterday's close;
    2  no report inside the window.

    THE SAME POPULATION THE CALENDAR LISTS. Tier 0 means "an earnings event is
    DATED on the scan date", which is what the bulk calendar's rows say - and
    that roster includes the names due to report AFTER the close, which have
    not reported yet. The screener's fallback below reproduces exactly that
    population, so the two paths rank the same rows.

    FRESHNESS RANKS THE SEARCH BUDGET, not the move size alone. On 2026-11-12
    the biggest movers were ALL earnings names, so ranking by |gap| could not
    tell them apart - and it left NBIS, which had reported THAT MORNING,
    outside the 5 slots while a name whose report was a day old took one. A
    report that is hours old has had minutes to be priced; a report from
    yesterday has had a whole session.
    """
    rec = cal_rec(c["name"])
    if rec:
        if rec["date"] == RUN_DATE:
            return 0
        if PREV_SESSION and rec["date"] == PREV_SESSION:
            return 1
        return 2
    # THE FALLBACK (2026-12-24). The bulk calendar is the source of record, but
    # it can be UNREACHABLE: api.nasdaq.com stopped answering from this egress
    # on 2026-12-18 and every fire since had zero calendar symbols. With an
    # empty calendar every US row scored 2, so the US slice of the catalyst
    # budget collapsed to ZERO and the biggest US movers were published with no
    # catalyst and no verdict (2026-12-22: PEPG +17.58%, UAMY +14.68%,
    # CGEM -10.61%). A budget must never be starved by an outage, so when the
    # calendar is silent the screener's own fields decide the tier:
    #   * the NEXT-report date == the scan date -> the name is DUE to report
    #     today, or reported and the field has not rolled over;
    #   * the LAST-report date == the scan date -> the field says it reported.
    # Both are SCREENS, so the tier only decides WHO gets looked up; the
    # research publishes the verdict.
    last_d, next_d = screener_earn_dates(c)
    if next_d == RUN_DATE or last_d == RUN_DATE:
        return 0
    if PREV_SESSION and (next_d == PREV_SESSION or last_d == PREV_SESSION):
        return 1
    return 2


# THE OUTLIER RESERVE (2026-12-27).
#
# The US slice of the catalyst budget is sized by the EARNINGS rows (event freshness
# 0 or 1), because this scanner explains earnings reactions. A move that no earnings
# event can explain therefore got no lookup at all, however large it was: on the
# 2026-12-24 fire XIFR printed +93.74% pre-market (us-eod confirmed +95.64% on 27M
# shares - a take-private bid) and was published as "no catalyst lookup (outside the
# per-run budget)", because the budget allocated 0 US lookups that morning. The
# biggest move of the day was the one row nobody looked at.
#
# So a small RESERVE of US lookups goes to the largest US movers whose earnings event
# cannot explain them (freshness 2), above a move floor. It is taken inside the US
# ceiling, so the foreign floors are never squeezed; when the ceiling binds, the
# reserve displaces the LAST-ranked earnings rows, not the first.
OUTLIER_RESERVE = 2          # US lookups reserved for the largest unexplained movers
OUTLIER_MIN_MOVE = 15.0      # |move| in percent that qualifies a row for the reserve


def outlier_rows(rows, freshness, k=OUTLIER_RESERVE, floor=OUTLIER_MIN_MOVE):
    """The k largest US movers that no dated earnings event explains.

    rows: the tagged US candidates (dicts with "name" and "mx", the larger of the
    pre-market and post-close move magnitudes). freshness: event_freshness, passed in
    so this stays pure. A row qualifies when freshness(row) == 2 and mx >= floor.
    """
    out = []
    for c in sorted(rows, key=lambda c: -(c.get("mx") or 0)):
        if len(out) >= k:
            break
        if (c.get("mx") or 0) >= floor and freshness(c) == 2:
            out.append(c)
    return out


def pick_us_targets(rows, freshness, alloc, reserve):
    """The US catalyst targets: the earnings ranking, with the reserve guaranteed.

    The ranking is unchanged - AMC reactions first, then event freshness, then the size
    of the move - and fills alloc minus the reserve; the reserve rows fill the rest.
    A reserve row that the ranking already picked is not counted twice.
    """
    ranked = sorted(rows, key=lambda c: (0 if c.get("tag") == "AMC_REACTION" else 1,
                                         freshness(c), -(c.get("mx") or 0)))
    keep = reserve[:max(0, alloc)]
    names = {c["name"] for c in keep}
    head = [c for c in ranked if c["name"] not in names][:max(0, alloc - len(keep))]
    return head + keep


def cal_event_cell(name):
    """The calendar-sourced EVENT line for a row nobody searched.

    It states the FACT - a report is dated on this day, per the Nasdaq
    earnings calendar - and says plainly that no headline was looked up, so
    the row carries NO earnings-driven verdict. The verdict follows the
    research, never the other way round.
    """
    rec = cal_rec(name)
    if not rec:
        # THE FALLBACK (2026-12-24): the screener's own fields carry the event
        # line for a US row the calendar has no record for. The wording names
        # the FIELD it came from, so no reader mistakes a screen for the source
        # of record - and it says WHY the calendar has no record, which is not
        # always "it did not answer": a calendar that answered can still have
        # no row for a symbol.
        _why = ("the bulk earnings calendar did not answer"
                if not health.get("calendar_symbols")
                else "the bulk earnings calendar has no record for this symbol")
        fb = US_ER_FALLBACK.get((name or "").strip().upper())
        if fb:
            _last, _next = fb
            # The REPORT comes first: a company that already reported today and
            # whose next-report field has not rolled over must not be published
            # as "results due today".
            if _last == RUN_DATE:
                return ("results, report date today (screener's last-report field - "
                        + _why + "; no headline lookup)")
            if _next == RUN_DATE:
                return ("results due today (screener's next-report field - "
                        + _why + "; no headline lookup)")
        return None
    when = "today" if rec["date"] == RUN_DATE else rec["date"]
    cell = (f"{cal_quarter_label(rec)} results, report date {when} "
            f"(Nasdaq earnings calendar; no headline lookup)")
    if rec.get("eps"):
        cell += f", consensus EPS {rec['eps']}"
    return cell


# ------------------------------------------------------------------ run state
# Assigned for real by the run below (NOW_ET at the reference-close step, the
# catalog and the lookup budget at the catalyst step). Declared here only so
# the functions above that read them can be called on their own - by a test,
# or by any code path that runs before the run assigns them.
NOW_ET = None          # yahoo_pct falls back to "now" when this is None
catalysts = {}         # ticker -> [{"catalyst", "earn", "region"}]
TARGET_SET = set()     # names inside this run's catalyst-lookup budget
CAL = {}               # the bulk earnings calendar: SYMBOL -> last report
PREV_SESSION = None    # the US session before RUN_DATE



def refuse_shifted_tables(text):
    """Refuse a table whose header is duplicated or whose row width disagrees.

    A duplicated header is how the 2026-12-03 guidance cell shifted every later
    column. A US headline row whose venue is a foreign exchange is a mixed table.
    """
    problems = []
    lines = text.splitlines()
    foreign = {
        "ASX", "LSE", "XETR", "XLON", "XPAR", "XAMS", "XBRU", "XMAD", "XSWX",
        "XSTO", "XHEL", "XOSL", "XCSE", "XICE", "XWBO", "XATH", "XDUB", "XLIS",
        "ETR", "FRA", "EPA", "AMS", "BRU", "MIL", "MAD", "STO", "HEL", "OSL",
    }
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            sep = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            if len(header) != len(sep):
                problems.append("%s: header has %d cells, separator has %d" % (section, len(header), len(sep)))
            seen = set()
            for cell in header:
                key = cell.lower()
                if key in seen:
                    problems.append("%s: duplicated column %s" % (section, cell))
                seen.add(key)
            venue_i = next((n for n, cell in enumerate(header) if cell.lower() == "venue"), None)
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                row = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if len(row) != len(header):
                    problems.append("%s: row has %d cells, header has %d" % (section, len(row), len(header)))
                if (venue_i is not None and "US" in section and "Headline" in section
                        and venue_i < len(row)):
                    venue = row[venue_i].upper()
                    if venue in foreign:
                        problems.append("%s: foreign venue %s in the US table" % (section, venue))
                j += 1
            i = j
            continue
        i += 1
    if problems:
        raise SystemExit("REFUSING shifted or mixed table:\n" + "\n".join(problems))
    return text


# ==== PURE-HELPERS-END ============================================================
# The self-heal runs HERE - after every definition, before the first network
# pass. It must stay below the END marker: inside the block, the test loader
# would execute it, and a real self-heal re-execs and overwrites the file
# under test. (It moved down from the end of the session helpers on
# 2026-11-15 together with the marker; defining more functions before it
# changes nothing, because nothing above this line performs a side effect.)
_self_heal()

_h = os.environ.get("_EARNINGS_SELF_HEALED", "")
if _h:
    _parts = _h.split("|")
    _v = _parts[0].split("->")
    SELF_HEALED["done"] = True
    SELF_HEALED["from"] = _v[0] if len(_v) > 0 else "?"
    SELF_HEALED["to"] = _v[1] if len(_v) > 1 else "?"
    SELF_HEALED["source"] = _parts[1] if len(_parts) > 1 else "?"


# ------------------------------------------------------------------ Pass A
pa = scan_or_empty("america",
          flist(("exchange", "in_range", US_VENUES),
                ("market_cap_basic", "egreater", 20000000000)),
          rng=(0, 250), sort={"sortBy": "market_cap_basic", "sortOrder": "desc"})
a_rows = [r["d"] for r in pa["data"]
          if g(r["d"], "exchange") not in US_DROP
          and "/" not in g(r["d"], "name")]          # drop US preferred (JPM/PC, BAC/PB)
a_dropped_pref = len([r for r in pa["data"]
                       if g(r["d"], "exchange") not in US_DROP
                       and "/" in g(r["d"], "name")])

# ------------------------------------------------------------------ Pass B
pb_up = scan_or_empty("america",
             flist(("exchange", "in_range", US_VENUES),
                   ("change", "egreater", 3),
                   ("market_cap_basic", "egreater", 1000000000),
                   ("close", "egreater", 5),
                   ("volume", "egreater", MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "change", "sortOrder": "desc"})
pb_dn = scan_or_empty("america",
             flist(("exchange", "in_range", US_VENUES),
                   ("change", "less", -3),
                   ("market_cap_basic", "egreater", 1000000000),
                   ("close", "egreater", 5),
                   ("volume", "egreater", MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "change", "sortOrder": "asc"})
b_up = [r["d"] for r in pb_up["data"] if g(r["d"], "exchange") not in US_DROP]
b_dn = [r["d"] for r in pb_dn["data"] if g(r["d"], "exchange") not in US_DROP]

# ------------------------------------------------------------------ Pass B2
# The US PRE-MARKET gap scan: "gapped today, flat yesterday". Two calls,
# because a scanner filter is AND-ed and one call cannot express
# "|pre-market move| >= 5%".
#
# COLUMN MEASUREMENT (2026-11-15, market `america`, US stocks). Both fields
# exist as a COLUMN and as a FILTER on this scanner, so the filter is real and
# not silently ignored (an unknown field returns 200 with ZERO rows, so the
# count is the proof): `premarket_change >= 5` returns 136 US names and
# `premarket_volume >= 10000` returns 601. The `gap` column exists too, but it
# is the REGULAR SESSION OPEN gap, not the pre-market move - measured on the
# same snapshot: LFTO's `gap` is +27.098% and equals (open 23.78 - prior close
# 18.71) / 18.71, while its `premarket_change` is +26.510% = (pre-market 23.67
# - 18.71) / 18.71. At the 08:00 ET fire the session has not opened, so `gap`
# is not knowable yet and `premarket_change` is the only correct column.
# (Cron #08's pre-market gapper filters the same two fields on the same
# scanner: `cloud-prompts/skills/stock-screener-suite/scripts/premarket_pull.py`.)
pb2_up = scan_or_empty("america",
             flist(("exchange", "in_range", US_VENUES),
                   ("market_cap_basic", "egreater", PREMARKET_GAP_MIN_MCAP),
                   ("close", "egreater", PREMARKET_GAP_MIN_CLOSE),
                   ("premarket_change", "egreater", PREMARKET_GAP_MIN_PCT),
                   ("premarket_volume", "egreater", PREMARKET_GAP_MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "premarket_change", "sortOrder": "desc"})
pb2_dn = scan_or_empty("america",
             flist(("exchange", "in_range", US_VENUES),
                   ("market_cap_basic", "egreater", PREMARKET_GAP_MIN_MCAP),
                   ("close", "egreater", PREMARKET_GAP_MIN_CLOSE),
                   ("premarket_change", "less", -PREMARKET_GAP_MIN_PCT),
                   ("premarket_volume", "egreater", PREMARKET_GAP_MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "premarket_change", "sortOrder": "asc"})
b2_up = [r["d"] for r in pb2_up["data"] if g(r["d"], "exchange") not in US_DROP]
b2_dn = [r["d"] for r in pb2_dn["data"] if g(r["d"], "exchange") not in US_DROP]

# ------------------------------------------------------------------ Pass C
eu_rows = []
for mkt, (home, venues, suffix) in EU_MARKETS.items():
    base = flist(("country", "equal", home),
                 ("market_cap_basic", "egreater", 1000000000),
                 ("close", "egreater", 5),
                 ("volume", "egreater", MIN_VOLUME))
    if venues:
        base.append({"left": "exchange", "operation": "in_range", "right": venues})
    for op, thr in (("egreater", 2.5), ("less", -2.5)):
        d = scan_or_empty(mkt, base + [{"left": "change", "operation": op, "right": thr}],
                 rng=(0, 150),
                 sort={"sortBy": "change", "sortOrder": "desc" if op == "egreater" else "asc"})
        if d.get("totalCount", 0) < 5:
            health["empty_markets"].append(f"{mkt}:{op}={d.get('totalCount')}")
        for r in d["data"]:
            eu_rows.append({"market": mkt, "suffix": suffix, "d": r["d"]})

# ONE COMPANY, ONE VENUE, BEFORE THE CAP IS SPENT. A company listed on
# several venues of the same market under several tickers (Schaeffler AG is
# `SHA0` on XETR and `SHA` on GETTEX) otherwise enters the pool twice, and the
# secondary venue's row - a stale print that implies the wrong reference base
# - can sort above the official one and take a per-market slot it cannot
# survive. Only the primary venue's row is kept. See prefer_primary_venue.
_eu_pool = eu_rows
eu_rows = []
for _mkt in EU_MARKETS:
    _part = [r for r in _eu_pool if r.get("market") == _mkt]
    _kept, _dropped = prefer_primary_venue(_part, _mkt)
    health["eu_venue_duplicates_dropped"] += _dropped
    eu_rows.extend(_kept)
_kept_ids = {id(r) for r in eu_rows}
for r in _eu_pool:                     # safety net: a row from an unknown market
    if id(r) not in _kept_ids:
        eu_rows.append(r)

seen = set()
eu_dedup = []
for r in eu_rows:
    n = g(r["d"], "name")
    if n in seen:
        continue
    seen.add(n)
    eu_dedup.append(r)
eu_dedup.sort(key=lambda r: -abs(g(r["d"], "change")))
# Per-market cap BEFORE the overall cap: the pool is diversified first, so the
# top-30 then draws across markets instead of being monopolised by one.
eu_capped, eu_rows_per_market = cap_per_market(eu_dedup, EU_MARKET_CAP)
eu_final = eu_capped[:30]
health["rows_per_market"] = eu_rows_per_market
# The candidates BEYOND each market's cap, in |move| order, kept for the
# backfill below: a row that dies at the reference-close gate must not take
# its market's slot with it.
eu_spare = {}
_capped_ids = {id(r) for r in eu_capped}
for r0 in eu_dedup:
    if id(r0) not in _capped_ids:
        eu_spare.setdefault(r0.get("market"), []).append(r0)

# ------------------------------------------------------------------ Pass D
pd_up = scan_or_empty("australia",
             flist(("country", "equal", "Australia"),
                   ("exchange", "in_range", ["ASX"]),
                   ("change", "egreater", 2.5),
                   ("market_cap_basic", "egreater", 500000000),
                   ("close", "egreater", 1),
                   ("volume", "egreater", MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "change", "sortOrder": "desc"})
pd_dn = scan_or_empty("australia",
             flist(("country", "equal", "Australia"),
                   ("exchange", "in_range", ["ASX"]),
                   ("change", "less", -2.5),
                   ("market_cap_basic", "egreater", 500000000),
                   ("close", "egreater", 1),
                   ("volume", "egreater", MIN_VOLUME)),
             rng=(0, 200), sort={"sortBy": "change", "sortOrder": "asc"})
au = [{"d": r["d"], "suffix": ASX_SUFFIX}
      for r in (pd_up["data"] + pd_dn["data"]) if g(r["d"], "exchange") == "ASX"]
au.sort(key=lambda r: -abs(g(r["d"], "change")))
au_capped, au_rows_per_market = cap_per_market(au, EU_MARKET_CAP)
au = au_capped[:25]

# ------------------------------------------------------------------ Pass E
# APAC / Gulf. Added 2026-11-11. Every one of these markets closes BEFORE the
# 08:00 ET fire, so the rows are SETTLED - no live-session caveat, the same
# treatment ASX gets. The market-cap floor is the ASX floor ($500M), not the
# EU $1B one: most APAC earnings action sits below $1B.
apac_rows = []
for mkt, (home, venues, suffix) in APAC_MARKETS.items():
    base = flist(("country", "equal", home),
                 ("market_cap_basic", "egreater", 500000000),
                 ("close", "egreater", 1),
                 ("volume", "egreater", MIN_VOLUME))
    if venues:
        base.append({"left": "exchange", "operation": "in_range", "right": venues})
    for op, thr in (("egreater", 2.5), ("less", -2.5)):
        d = scan_or_empty(mkt, base + [{"left": "change", "operation": op, "right": thr}],
                 rng=(0, 150),
                 sort={"sortBy": "change", "sortOrder": "desc" if op == "egreater" else "asc"})
        if d.get("totalCount", 0) < 5:
            health["empty_markets"].append(f"{mkt}:{op}={d.get('totalCount')}")
        for r in d["data"]:
            ex = g(r["d"], "exchange")
            apac_rows.append({"market": mkt, "suffix": suffix,
                               "yahoo_suffix": YAHOO_SUFFIX_BY_EXCHANGE.get(ex, suffix),
                               "d": r["d"]})
apac_seen = set()
apac_dedup = []
for r in apac_rows:
    n = g(r["d"], "name")
    if n in apac_seen:
        continue
    apac_seen.add(n)
    apac_dedup.append(r)
apac_dedup.sort(key=lambda r: -abs(g(r["d"], "change")))
apac_capped, apac_rows_per_market = cap_per_market(apac_dedup, APAC_MARKET_CAP)
apac = apac_capped[:25]
health["rows_per_market_apac"] = apac_rows_per_market

# ------------------------------------------------------------------ US merge
def _us_candidate(d):
    """The per-symbol record one US pass row contributes to the merge."""
    return {"name": g(d, "name"), "ex": g(d, "exchange"),
            "country": g(d, "country"),
            "kind": (g(d, "type") or "").strip().lower(),
            "desc": (g(d, "description") or "").strip(),
            "close": g(d, "close"), "change": g(d, "change"),
            "vol": g(d, "volume"), "mcap": g(d, "market_cap_basic"),
            "pm": g(d, "premarket_change"), "po": g(d, "postmarket_change"),
            "pmc": g(d, "premarket_close"),
            "er": g(d, "earnings_release_date"),
            "ern": g(d, "earnings_release_next_date"), "pass": set()}


us = {}
for d in a_rows + b_up + b_dn:
    sym = d[IDX["name"]]
    if "/" in sym:
        continue
    c = us.setdefault(sym, _us_candidate(d))
    if d in a_rows:
        c["pass"].add("A")
    if d in b_up:
        c["pass"].add("B_up")
    if d in b_dn:
        c["pass"].add("B_dn")
    for k, key in (("pm", "premarket_change"), ("po", "postmarket_change"),
                   ("pmc", "premarket_close")):
        if c[k] is None and g(d, key) is not None:
            c[k] = g(d, key)

# Pass B2 is merged LAST, so a name that is already a Pass A or Pass B row KEEPS
# that row - the one-table rule: exactly one row, in exactly one table - and the
# B2 hit is recorded as a DEDUPE rather than as a second row. `b2_only` is the
# set of names the B2 pass contributed on its own; `b2_dedup` is the set it
# found already covered.
b2_dedup = set()
b2_only = set()
for d in b2_up + b2_dn:
    sym = d[IDX["name"]]
    if "/" in sym:
        continue
    label = "B2_up" if d in b2_up else "B2_dn"
    if sym in us:
        us[sym]["pass"].add(label)
        b2_dedup.add(sym)
    else:
        us[sym] = _us_candidate(d)
        us[sym]["pass"].add(label)
        b2_only.add(sym)
    for k, key in (("pm", "premarket_change"), ("po", "postmarket_change"),
                   ("pmc", "premarket_close")):
        if us[sym][k] is None and g(d, key) is not None:
            us[sym][k] = g(d, key)

# The screener's own earnings fields, kept per US row: they are the
# fallback for the tier and for the event cell when the bulk calendar does not
# answer (the calendar is the source of record when it does).
for _us_sym, _us_row in us.items():
    _us_last, _us_next = screener_earn_dates(_us_row)
    US_ER_FALLBACK[_us_sym.upper()] = (_us_last, _us_next)

tagged, quiet, bod = [], [], []
for sym, c in us.items():
    pm, po = c["pm"], c["po"]
    if pm is None and po is None:
        tag = "BOD"
    elif po is not None and abs(po) > 3:
        tag = "AMC_REACTION"
    elif pm is not None and abs(pm) > 2:
        tag = "PRE_GAP"
    else:
        tag = "QUIET"
    c["tag"] = tag
    c["mx"] = max(abs(pm) if pm is not None else 0, abs(po) if po is not None else 0)
    if tag == "BOD":
        bod.append((sym, c))
    elif tag == "QUIET":
        quiet.append((sym, c))
    else:
        tagged.append((sym, c))
tagged.sort(key=lambda t: -t[1]["mx"])
quiet.sort(key=lambda t: -t[1]["mx"])
bod.sort(key=lambda t: -t[1]["mx"])

# ------------------------------------------------- reference close, resolved first
# The reference close is resolved BEFORE any table is built, and the candidate
# universe is filtered against it. A row whose screener-implied reference close
# disagrees with the authoritative one is measured against a STALE close - a
# phantom move - and is dropped, with the drop counted and published rather
# than silently filtered.
NOW_ET = (datetime.datetime.strptime(REPLAY_DATE + " 08:03:52", "%Y-%m-%d %H:%M:%S").replace(tzinfo=ET)
          if REPLAY_DATE else datetime.datetime.now(ET))
us_line_index = build_us_line_index()


ADR_TEXT_MARKERS = ("depositary", "american depositary", "new york registry shares",
                    "sponsored adr")


def is_adr_security(kind, desc):
    """Is this US-venue security a DEPOSITARY form?

    The instrument form comes from the security itself - the scanner's `type`
    column ("dr" for a depositary form) and its description - NEVER from the
    issuer's country. The old rule ("country != United States => ADR") was
    wrong for every foreign-incorporated company whose US line is the PRIMARY
    listing in ordinary shares: 16 of the 115 US rows on 2026-11-12 carried
    the label, and most of them (NBIS = Nebius Group N.V. Class A ordinary
    shares on Nasdaq, AEM, TSEM, NVMI, FN, IREN, DPC) are NOT depositary
    forms. A security with no evidence either way is NOT called an ADR.
    """
    if (kind or "").strip().lower() == "dr":
        return True
    s = (desc or "").lower()
    return any(m in s for m in ADR_TEXT_MARKERS)


def attach_us(row, c):
    """Attach the resolved reference close and the US-tradeability to a US row."""
    c["ref"] = row
    if c.get("country") in (None, "United States"):
        c["us_tradeable"] = "US-listed"
    elif is_adr_security(c.get("kind"), c.get("desc")):
        c["us_tradeable"] = "US-listed (ADR)"
    else:
        c["us_tradeable"] = "US-listed"
    return row


# Every company's ticker spellings, for the reference-close fallback. Built
# from the pools this run has already collected - no extra network call.
COMPANY_SYMBOLS = build_company_index()

us_ref = {}
tagged_keep = []
for sym, c in tagged:
    r = cross_check(c["name"], c["change"], c["close"], "", "US", live_session=False, venue="US",
                description=c.get("desc"))
    # The reference close is a HARD GATE: a row whose base could not be resolved
    # cannot be published (it would carry '—' in the Ref close / Ref source /
    # Ref asof / US tradeable columns and break ARTIFACT FORMAT CONTRACT v2).
    # The EU and AU passes already filtered their rows on the same gate; the US
    # headline pass did not, so a row whose Yahoo lookup failed was rendered
    # with dashes. It is dropped here instead; cross_check() counts the drop in
    # one place, so every pass counts it the same way.
    if r:
        us_ref[sym] = r
        attach_us(r, c)
        tagged_keep.append((sym, c))
    time.sleep(0.35)
tagged = tagged_keep
quiet_keep = []
for sym, c in quiet[:15]:
    r = cross_check(c["name"], c["change"], c["close"], "", "US", live_session=False, venue="US",
                description=c.get("desc"))
    if r:
        us_ref[sym] = r
        attach_us(r, c)
        quiet_keep.append((sym, c))
    time.sleep(0.35)
quiet = quiet_keep

# The Pass B2 coverage counters. `published` is counted AFTER the reference-close
# hard gate, because a B2 row can still be dropped there - a candidate that
# never reaches a table is not coverage, and publishing the scan-side count
# would overstate it.
B2_STATS = {"candidates": len(b2_dedup) + len(b2_only),
            "up": len({g(d, "name") for d in b2_up}),
            "down": len({g(d, "name") for d in b2_dn}),
            "deduped": len(b2_dedup),
            "published": sum(1 for sym, _ in tagged if sym in b2_only)
                        + sum(1 for sym, _ in quiet if sym in b2_only)}
health["pass_b2"] = B2_STATS

eu_res, eu_keep = {}, []
eu_dead = {}
for r0 in eu_final:
    d = r0["d"]
    r = cross_check(g(d, "name"), g(d, "change"), g(d, "close"), r0["suffix"],
                    r0["market"], live_session=not SETTLE_MODE, venue=r0["market"],
                    description=g(d, "description"))
    if r:
        eu_res[g(d, "name")] = r
        r0["ref"] = r
        eu_keep.append(r0)
    else:
        # The row died at the gate. It must not take its market's slot with it.
        eu_dead[r0["market"]] = eu_dead.get(r0["market"], 0) + 1
    time.sleep(0.35)

# BACKFILL. A row dropped at the reference-close gate would otherwise leave
# its market one row short of its cap for the whole run - the slot is spent on
# a name that is never published (measured 2026-12-01: GFIN.L died on a stale
# reference and the UK published 3 of its 4). Each market that lost a row
# gets its next candidate, gated exactly the same way. The cost is ONE extra
# Yahoo call per DEAD row, and no extra call at all when nothing dies.
for _mkt, _n in eu_dead.items():
    _have = len([x for x in eu_keep if x.get("market") == _mkt])
    for r0 in eu_spare.get(_mkt, [])[:_n]:
        if _have >= EU_MARKET_CAP:
            break
        d = r0["d"]
        r = cross_check(g(d, "name"), g(d, "change"), g(d, "close"), r0["suffix"],
                        _mkt, live_session=not SETTLE_MODE, venue=_mkt,
                        description=g(d, "description"))
        if r:
            eu_res[g(d, "name")] = r
            r0["ref"] = r
            r0["backfilled"] = True
            eu_keep.append(r0)
            _have += 1
        time.sleep(0.35)

# The caps apply to the SURVIVORS: the backfill never exceeds a market's cap,
# and the global cut is taken after the merge, so a backfilled row is ranked by
# its own move instead of being appended behind the survivors.
eu_keep, eu_rows_per_market = cap_per_market(eu_keep, EU_MARKET_CAP)
eu_keep.sort(key=lambda r0: -abs(g(r0["d"], "change")))
eu_final = eu_keep[:30]
health["rows_per_market"] = eu_rows_per_market
health["eu_backfilled_rows"] = len([r for r in eu_keep if r.get("backfilled")])

au_res, au_keep = {}, []
for r0 in au:
    d = r0["d"]
    r = cross_check(g(d, "name"), g(d, "change"), g(d, "close"), r0["suffix"],
                    "AU", live_session=False, venue="AU",
                    description=g(d, "description"))
    if r:
        au_res[g(d, "name")] = r
        r0["ref"] = r
        au_keep.append(r0)
    time.sleep(0.35)
au = au_keep

apac_res, apac_keep = {}, []
for r0 in apac:
    d = r0["d"]
    r = cross_check(g(d, "name"), g(d, "change"), g(d, "close"),
                    r0.get("yahoo_suffix") or r0["suffix"],
                    r0["market"], live_session=False, venue=r0["market"],
                    description=g(d, "description"))
    if r:
        apac_res[g(d, "name")] = r
        r0["ref"] = r
        apac_keep.append(r0)
    time.sleep(0.35)
apac = apac_keep

# ------------------------------------------------------- one-table rule: dedupe
# Each name appears EXACTLY ONCE in the markdown. A symbol that is both a
# US-venue line and a foreign-primary line keeps the US row: it carries the
# extended-hours columns and it is the line a US reader can trade.
tagged_names = {c["name"] for _, c in tagged} | {c["name"] for _, c in quiet}
cross_region_dropped = []
eu_final2 = []
for r0 in eu_final:
    if g(r0["d"], "name") in tagged_names:
        cross_region_dropped.append(f"{g(r0['d'],'name')}@{r0['market']}")
        continue
    eu_final2.append(r0)
eu_final = eu_final2
au_names = {g(r0["d"], "name") for r0 in au}
cross_region_dropped += [f"{g(r0['d'],'name')}@AU" for r0 in au
                         if g(r0["d"], "name") in tagged_names]
au = [r0 for r0 in au if g(r0["d"], "name") not in tagged_names]

# The APAC/Gulf rows obey the one-table rule too: a name already published as
# a US line (or as a European line) keeps that row and the APAC row is
# dropped and counted, so nothing appears twice in the markdown.
apac_names = {g(r0["d"], "name") for r0 in apac}
foreign_names = {g(r0["d"], "name") for r0 in eu_final} | au_names
cross_region_dropped += [f"{g(r0['d'],'name')}@{r0['market']}" for r0 in apac
                         if g(r0["d"], "name") in tagged_names | foreign_names]
apac = [r0 for r0 in apac
        if g(r0["d"], "name") not in tagged_names | foreign_names]

# ------------------------------------------------------------- pre-market check
# Independent check of the US pre-market column - the headline number of the
# table - using Yahoo's 1-minute pre/post feed as the second source, against
# the IMMEDIATELY PRIOR session's close (not the prior-prior one).
pmc = health["premarket_check"]
for sym, c in tagged[:10]:
    if c["pm"] is None:
        continue
    prior = us_ref.get(sym, {}).get("prior_close")
    v = yahoo_premarket(sym, prior, now_et=NOW_ET)
    if v is None:
        pmc["unavailable"] += 1
        degrade("yahoo_premarket_check.unavailable",
                f"{sym}: Yahoo's 1-minute pre-market feed returned no usable print")
        continue
    pmc["checked"] += 1
    d = abs(v[0] - c["pm"])
    if d <= 1.0:
        pmc["within_1pp"] += 1
    if d <= 3.0:
        pmc["within_3pp"] += 1
    else:
        pmc["outliers"].append({"symbol": sym, "tv": round(c["pm"], 3),
                                 "yahoo": v[0], "delta": round(d, 3),
                                 "yahoo_asof": v[1]})
    time.sleep(0.35)


# ------------------------------------------------------------------- rendering
def pct(v):
    return "—" if v is None else f"{v:.2f}"


def er_cell(name, region=None, er_epoch=None, market=None):
    """The row's LAST earnings date, with its age.

    The source chain is `earnings_date_for`: the RESEARCHED date first (the
    agent read it off the issuer's release while fetching the headline), then
    the bulk calendar (US), then the ASX announcements feed (AU), and only
    then the screener's field - which lags.
    """
    last, _src = earnings_date_for(name, region, er_epoch, market)
    if not last:
        return "—"
    age = (NOW_ET.date() -
           datetime.datetime.strptime(last, "%Y-%m-%d").date()).days
    return f"{last} ({age}d ago)" if age >= 0 else f"{last}"


def multiple(move, avg):
    """move_vs_avg_daily: the reaction divided by the name's own average move."""
    if move is None or not avg:
        return "n/a"
    return f"{abs(move) / avg:.1f}x"


def ref_cols(r):
    """The reference-close columns every published row must carry."""
    if not r:
        return "—", "—", "—", "—"
    return (f"{r['ref_close']:.2f}", r["ref_close_source"], r["ref_close_asof"],
            r.get("session_asof") or "—")


def settle_state(r):
    """`live` when the row's session bar is an in-progress bar, else `settled`.

    Derived from the SAME Yahoo bar resolution that validates the reference
    close, so it is a measurement and not an assumption. The EU/UK session is
    still open at the 08:00 ET fire (it closes 11:30 ET in winter), so its
    rows read `live` - the reader is told, ON THE ROW, that the move is a
    mid-session snapshot rather than the session's result. Measured over the
    2026-11-05/06/09 runs, about half the EU rows finished more than 1pp away
    from the settled move (worst case 12.7pp).
    """
    if not r:
        return "—"
    return "live" if r.get("mode") == "live" else "settled"


def _settle_summary():
    """One line: how many published foreign rows are live vs settled."""
    rows = ([("EU/UK", r) for r in eu_final] + [("ASX", r) for r in au]
            + [("APAC/Gulf", r) for r in apac])
    live = sum(1 for _, r in rows if settle_state((r or {}).get("ref")) == "live")
    return (f"{len(rows) - live} settled, {live} live (a live row's move is a "
            f"mid-session snapshot, not the session's result)")


def headline_move(c):
    """The move a row is really about: the extended-hours print for a US row."""
    if c.get("pm") is not None and c.get("tag") == "PRE_GAP":
        return c["pm"]
    return c.get("change")


def us_tradeable_foreign(name, country):
    """ADR / US-listed / none for a foreign row."""
    m = match_us_line(name, country, us_line_index)
    if not m:
        return "none"
    # The US line's FORM comes from the index (stock vs dr), so a foreign
    # issuer whose US line is its primary ordinary share is not called an ADR.
    if m[2] == "dr":
        return f"ADR ({m[1]}:{m[0]})"
    return f"US line ({m[1]}:{m[0]})"


# --------------------------------------------------------------- catalyst merge
# The catalyst rides in the row's last column. The catalog file is READ and
# MERGED by ticker AND region (parse_catalyst_file / catalyst_cell, defined in
# the PURE-HELPERS block above so they can be tested); there is no separate
# `## Catalysts` section, so a name can never appear twice in the markdown.
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(CAT_DIR, exist_ok=True)
CAT_FILE = f"{CAT_DIR}/{RUN_DATE}.md"


# ------------------------------------------- settlement: the morning run's inputs
# WHY (2026-11-11). The 12:15 ET settlement pass reads TWO files the 08:00 ET
# scan produced: the morning artifact (the `Move @08:00` and `Δ vs scan`
# columns) and the catalyst catalog (the catalyst cell). Both live ONLY in the
# 08:00 run's sandbox - `/workspace` is a per-session mount, so a fresh 12:15
# sandbox starts with NEITHER file. Measured on the 2026-11-11 fire: with no
# morning artifact the slot's headline measurement - the scan-to-close drift -
# was uncomputable, and with no catalog every published row carried "no
# catalyst lookup" even though the morning had researched 14 catalysts (BICO,
# FNM and ENR among them).
#
# The fix RECOVERS them; it does not re-research. The morning artifact IS
# published to the outputs repo, and the catalog's content IS the morning
# artifact's own catalyst column, so the settlement pass fetches the artifact
# and rebuilds the catalog from it - the morning run's research copied
# VERBATIM, under a PROVENANCE note, with no fabricated cell. If the fetch
# fails the run degrades exactly as it did before (empty `Move @08:00`, honest
# placeholder catalyst), so the recovery can never make the artifact worse.
NO_RESEARCH_CATALYST = ("no catalyst lookup", "pending catalyst lookup",
                         "not performed", "outside the per-run budget",
                         "lookup not performed", "no lookup performed")


def _http_get(urls):
    """GET the first URL whose body is usable. urls: [(label, curl_args)]."""
    for label, args in urls:
        try:
            r = subprocess.run(["curl", "-sS", "-L", "--max-time", "30"] + args,
                               capture_output=True, text=True, timeout=45)
            body = r.stdout or ""
            if body and '"message"' not in body[:200]:
                return body, label
        except Exception:
            continue
    return None, None


def _atomic_write(path, text):
    """Write via a temp file + os.replace - /workspace is a shared mount and a
    half-written artifact is worse than no artifact."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(tmp, path)


def _fetch_morning_artifact():
    """The 08:00 ET scan's PUBLISHED artifact. Returns (text, source)."""
    token = os.environ.get("GITHUB_TOKEN", "")
    path = f"earnings/{MORNING_ARTIFACT}"
    urls = []
    if token:
        urls.append(("api-token", ["-H", "Accept: application/vnd.github.raw",
                                   "-H", "Authorization: Bearer " + token,
                                   f"https://api.github.com/repos/{API_OWNER}/{API_REPO}/contents/{path}?ref=main"]))
    urls.append(("api", ["-H", "Accept: application/vnd.github.raw",
                          f"https://api.github.com/repos/{API_OWNER}/{API_REPO}/contents/{path}?ref=main"]))
    urls.append(("raw", [f"{RAW_REPO}/main/{path}"]))
    body, src = _http_get(urls)
    if not body:
        return None, None
    # The body must LOOK like the morning scan - a 404 page or an API error
    # body is not a morning artifact, and parsing it would publish nonsense.
    if "Earnings reaction scanner" not in body or "## EU/UK" not in body:
        return None, None
    return body, src


def _rebuild_catalyst_catalog(morning_text):
    """Rebuild the catalyst catalog from the morning artifact's catalyst column.

    Returns the number of researched catalysts recovered, or -1 when there is
    nothing to recover. NEVER overwrites an existing catalog file: that file is
    the agent's research and must survive a re-run.
    """
    region_of = {"US — Headline table": "US", "US — QUIET one-liners": "US",
                 "EU/UK — Headline table": "EU", "AU (ASX) — Headline table": "AU",
                 "APAC/Gulf — Headline table": "APAC/Gulf"}
    rows = []
    for m in re.finditer(r"^## ([^\n]*)\n(.*?)(?=^## |\Z)", morning_text, re.M | re.S):
        region = region_of.get(m.group(1))
        if not region:
            continue
        lines = [l for l in m.group(2).splitlines() if l.strip().startswith("|")]
        if not lines:
            continue
        head = [c.strip() for c in re.split(r"(?<!\\)\|", lines[0].strip())]
        head = head[1:] if head and head[0] == "" else head
        try:
            ti, ei, ci = head.index("Ticker"), head.index("Earn"), head.index("Catalyst")
        except ValueError:
            continue
        for line in lines[2:]:
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())]
            cells = cells[1:] if cells and cells[0] == "" else cells
            if len(cells) <= max(ti, ei, ci):
                continue
            tick, cat, earn = cells[ti], cells[ci], cells[ei]
            if not tick or not cat:
                continue
            if any(x in cat.lower() for x in NO_RESEARCH_CATALYST):
                continue
            rd = ""
            _m = re.search(r"reported\s+(\d{4}-\d{2}-\d{2})", cat or "", re.I)
            if _m:
                rd = _m.group(1)
            rows.append((tick, region, cat, earn, rd))
    if not rows:
        return -1
    body = ["Catalyst lookups: the per-run budget of the 08:00 ET scan.",
            "",
            "PROVENANCE: this file was REBUILT by the 12:15 ET settlement pass from",
            f"the 08:00 ET scan's published artifact (earnings/{MORNING_ARTIFACT}),",
            "because the morning run's local catalog file is not carried into this",
            "sandbox. Every cell below is the morning run's own researched catalyst,",
            "copied VERBATIM - no new catalyst research was performed here.",
            "",
            "| Ticker | Region | Catalyst | Earnings-driven | Report date |",
            "|---|---|---|---|---|"]
    for tick, region, cat, earn, rdate in rows:
        body.append(f"| {tick} | {region} | {cat} | {earn} | {rdate} |")
    _atomic_write(CAT_FILE, "\n".join(body) + "\n")
    return len(rows)


# Provenance of the two inputs the settlement pass depends on. Published in the
# artifact's source health so the reader knows where they came from.
INPUT_PROV = {"morning": "", "catalog": ""}
if SETTLE_MODE:
    _mpath = os.path.join(OUT_DIR, MORNING_ARTIFACT)
    if os.path.exists(_mpath):
        INPUT_PROV["morning"] = "found locally"
        with open(_mpath, encoding="utf-8") as fh:
            _morning_text = fh.read()
    else:
        _morning_text, _msrc = _fetch_morning_artifact()
        if _morning_text:
            _atomic_write(_mpath, _morning_text)
            INPUT_PROV["morning"] = f"fetched from the outputs repo ({_msrc})"
        else:
            _morning_text = ""
            INPUT_PROV["morning"] = ("NOT FOUND - the scan-to-close comparison is "
                                     "unavailable for this run")
    if os.path.exists(CAT_FILE):
        INPUT_PROV["catalog"] = "found locally"
    elif _morning_text:
        _n = _rebuild_catalyst_catalog(_morning_text)
        INPUT_PROV["catalog"] = (f"rebuilt from the morning artifact ({_n} researched "
                                  f"catalysts recovered)") if _n > 0 else (
            "NOT FOUND - every row publishes the honest placeholder")
    else:
        INPUT_PROV["catalog"] = "NOT FOUND - every row publishes the honest placeholder"

catalysts, catalyst_note = parse_catalyst_file(CAT_FILE)

# ---------------------------------------------------- the bulk calendar, fetched once
CAL_DATES = []
for _off in range(CALENDAR_LOOKBACK_DAYS + 1):
    CAL_DATES.append((datetime.datetime.strptime(RUN_DATE, "%Y-%m-%d").date()
                      - datetime.timedelta(days=_off)).isoformat())
CAL = fetch_earnings_calendar(CAL_DATES)
health["asx_ann_calls"] = 1
ASX_ANN = fetch_asx_announcements()
PREV_SESSION = prior_session_date(RUN_DATE, "US")


# cal_rec / cal_last_date / event_freshness / cal_event_cell live in the
# PURE-HELPERS block above (they read CAL and PREV_SESSION at call time).


# The rows whose published earnings date the screener got wrong. Published, not
# silently corrected: a row that carried the previous quarter's date while it
# had reported that morning is a defect in a PUBLISHED FIELD.
STALE_FIELD_ROWS = []
for _sym, _c in tagged + quiet:
    _cd = cal_last_date(_c["name"])
    _sd = epoch_date(_c.get("er"))
    if _cd and _sd and _cd != _sd:
        STALE_FIELD_ROWS.append({"ticker": _c["name"], "screener": _sd,
                                 "calendar": _cd})
health["earnings_field_stale_rows"] = len(STALE_FIELD_ROWS)

# The per-run catalyst budget, allocated BY THE EVIDENCE GAP.
#
# The US slice covers the rows whose earnings event can still explain TODAY's
# move (freshness 0) plus the next freshest ones, bounded by the ceiling. The
# FLOORS (EU 3, AU 2, APAC 3) are never squeezed, because no bulk calendar
# reaches those markets - they are the regions where a search is the only way
# to know. Whatever the US slice does not need goes to the region with the
# most unexplained rows.
FRESH_US = [c for _, c in tagged if event_freshness(c) == 0]
NEAR_US = [c for _, c in tagged if event_freshness(c) == 1]
# The US rows the calendar could not cover, tiered from the screener's own
# fields. Counted and PUBLISHED: a reader must be able to see how much of the
# US tier rests on a screen rather than on the source of record.
CAL_FALLBACK_ROWS = []
SUSPECT_STALE_ROWS = []
for _fb_sym, _fb_row in tagged + quiet:
    if cal_rec(_fb_row["name"]):
        continue
    _fb_last, _fb_next = screener_earn_dates(_fb_row)
    if _fb_next == RUN_DATE or _fb_last == RUN_DATE:
        CAL_FALLBACK_ROWS.append({"ticker": _fb_row["name"], "tier": 0,
                                  "screener_next": _fb_next,
                                  "screener_last": _fb_last})
        if _fb_last != RUN_DATE:
            # The published date is the field's value (a quarter old at worst);
            # it is NOT replaced by an inferred date - a date you cannot confirm
            # is a date you must not assert - but the reader is told.
            SUSPECT_STALE_ROWS.append({"ticker": _fb_row["name"],
                                       "screener_last_report": _fb_last,
                                       "next_report": _fb_next})
    elif PREV_SESSION and (_fb_next == PREV_SESSION or _fb_last == PREV_SESSION):
        CAL_FALLBACK_ROWS.append({"ticker": _fb_row["name"], "tier": 1,
                                  "screener_next": _fb_next,
                                  "screener_last": _fb_last})
health["calendar_fallback_rows"] = len(CAL_FALLBACK_ROWS)
health["calendar_fallback_fresh"] = len([r for r in CAL_FALLBACK_ROWS
                                         if r["tier"] == 0])
health["suspect_stale_field_rows"] = len(SUSPECT_STALE_ROWS)
US_CEIL = max(0, CATALYST_TOTAL_CAP - FOREIGN_FLOORS)
CAT_ALLOC = {"US": min(US_CEIL, len(FRESH_US) + len(NEAR_US)),
             "EU": CATALYST_BUDGET["EU"], "AU": CATALYST_BUDGET["AU"],
             "APAC": CATALYST_BUDGET["APAC"]}
# THE OUTLIER RESERVE: the largest unexplained US movers get a lookup too (see
# outlier_rows), inside the US ceiling.
OUTLIER_US = outlier_rows([c for _, c in tagged], event_freshness)
CAT_ALLOC["US"] = min(US_CEIL, CAT_ALLOC["US"] + len(OUTLIER_US))
health["catalyst_outlier_reserve"] = len(OUTLIER_US)
_leftover = max(0, CATALYST_TOTAL_CAP - sum(CAT_ALLOC.values()))
_pools = {"EU": len(eu_final), "AU": len(au), "APAC": len(apac)}
for _reg in sorted(_pools, key=lambda k: (-_pools[k], k)):
    if _leftover <= 0:
        break
    _add = min(_leftover, max(0, _pools[_reg] - CAT_ALLOC[_reg]))
    CAT_ALLOC[_reg] += _add
    _leftover -= _add

# The US targets: AMC reactions first (the artifact's strongest), then by
# event freshness, then by the size of the move.
targets_us = pick_us_targets([c for _, c in tagged], event_freshness,
                             CAT_ALLOC["US"], OUTLIER_US)
targets_eu = [g(r0["d"], "name") for r0 in
              sorted(eu_final, key=next_earn_rank)[:CAT_ALLOC["EU"]]]
def au_freshness(r0):
    """0 when the ASX feed says this name REPORTED in the last ASX session.

    The ASX announcements feed is the AU answer to the stale earnings date:
    it names the companies whose results landed in the last session, and
    that is the freshest event on the market - the same rule the US follows
    with the bulk calendar.
    """
    return 0 if (g(r0["d"], "name") or "").upper() in ASX_ANN else 1


targets_au = [g(r0["d"], "name") for r0 in
              sorted(au, key=lambda r0: (au_freshness(r0), next_earn_rank(r0)))[:CAT_ALLOC["AU"]]]
targets_apac = [g(r0["d"], "name") for r0 in
                sorted(apac, key=next_earn_rank)[:CAT_ALLOC["APAC"]]]
TARGET_SET = (set(c["name"] for c in targets_us) | set(targets_eu)
              | set(targets_au) | set(targets_apac))

# The catalog file is the agent's input, so a starter skeleton is written when
# it is missing. It is NEVER overwritten: a re-run must not wipe the agent's
# catalyst research.
if not os.path.exists(CAT_FILE):
    _budget_total = sum(CAT_ALLOC.values())
    with open(CAT_FILE, "w") as fh:
        fh.write("Catalyst lookups: "
                 f"{CAT_ALLOC['US']} US + {CAT_ALLOC['EU']} EU + "
                 f"{CAT_ALLOC['AU']} AU + {CAT_ALLOC['APAC']} APAC/Gulf = "
                 f"{_budget_total}"
                 " per run - the skill's cap, allocated by the evidence gap.\n")
        fh.write("The US slice is the rows whose earnings event can still explain\n")
        fh.write("TODAY's move - the bulk earnings calendar dates them - so the\n")
        fh.write("freshest events are researched first, and a name whose report\n")
        fh.write("was a session old does not outrank one that reported this\n")
        fh.write("morning. A row the calendar covers but that is NOT listed here\n")
        fh.write("keeps its calendar event line and carries NO verdict.\n")
        fh.write("Fill the Catalyst cell for every ticker below, then re-run the\n")
        fh.write("pipeline - the catalyst is merged into that ticker's row in the\n")
        fh.write("artifact, so a re-run never wipes this file. Never fabricate a\n")
        fh.write('headline: "no fresh catalyst found" is a valid cell.\n')
        fh.write("The REPORT DATE column takes the date the research read off the\n")
        fh.write("issuer's own release - the same page the headline came from - and\n")
        fh.write("it is the best source for the published 'Last earnings' date. Put\n")
        fh.write("the same date in the headline as '(reported YYYY-MM-DD)'.\n")
        fh.write("A ticker whose lookup you did NOT perform must leave the\n")
        fh.write("Earnings-driven cell EMPTY - the pipeline publishes no verdict\n")
        fh.write('for an unresearched row ("—" is the honest value).\n\n')
        fh.write("| Ticker | Region | Catalyst | Earnings-driven | Report date |\n")
        fh.write("|---|---|---|---|---|\n")
        for c in targets_us:
            fh.write(f"| {c['name']} | US | | | |\n")
        for n in targets_eu:
            fh.write(f"| {n} | EU | | | |\n")
        for n in targets_au:
            fh.write(f"| {n} | AU | | | |\n")
        for n in targets_apac:
            fh.write(f"| {n} | APAC/Gulf | | | |\n")
    catalysts, catalyst_note = parse_catalyst_file(CAT_FILE)


# The region-matched catalyst merge (_REGION_ALIASES, _same_region, catalyst_cell,
# verdict_for) lives in the PURE-HELPERS block above, so it is tested.


# ----------------------------------------------------------------- Actionable
def reaction_rows(region):
    """The published rows of a region, as dicts the actionable layer reads.

    Each row carries the reaction itself (`move`), the name's own average daily
    move (`avg`), and the pair that says whether the reaction is still
    EXTENDING: `ext` is the move that is happening now and `base` is the move
    it follows.
      US    ext = the extended-hours print, base = the regular session's move
      EU/UK ext = the live session's move, base = the last completed session
      AU    ext = the last session's move, base = the one before it
    """
    out = []
    if region == "US":
        for sym, c in tagged:
            r = us_ref.get(sym)
            ext = c["pm"] if c.get("pm") is not None else c.get("po")
            out.append({"name": c["name"], "move": headline_move(c),
                        "avg": (r or {}).get("avg_daily_move"), "ref": r,
                        "session_move": c["change"], "ext": ext,
                        "base": c["change"],
                        "tradeable": c.get("us_tradeable", "—")})
    elif region == "EU":
        for r0 in eu_final:
            d = r0["d"]
            r = r0["ref"]
            out.append({"name": g(d, "name"), "move": g(d, "change"),
                        "avg": (r or {}).get("avg_daily_move"), "ref": r,
                        "session_move": g(d, "change"), "ext": g(d, "change"),
                        "base": (r or {}).get("prev_move"),
                        "tradeable": us_tradeable_foreign(g(d, "name"), g(d, "country"))})
    else:
        for r0 in au:
            d = r0["d"]
            r = r0["ref"]
            out.append({"name": g(d, "name"), "move": g(d, "change"),
                        "avg": (r or {}).get("avg_daily_move"), "ref": r,
                        "session_move": g(d, "change"), "ext": g(d, "change"),
                        "base": (r or {}).get("prev_move"),
                        "tradeable": us_tradeable_foreign(g(d, "name"), g(d, "country"))})
    return out


def not_yet_priced(region, rows):
    """The one name whose reaction looks least settled - a HYPOTHESIS, never a call.

    The test is computable and states its own evidence: the reaction is still
    EXTENDING (the move that is happening now is larger in magnitude than the
    move it follows) and it is large relative to the name's own average daily
    move. The artifact makes no direction or trade statement.
    """
    best = None
    for r in rows:
        mv = r.get("move")
        avg = r.get("avg")
        if mv is None or not avg:
            continue
        mult = abs(mv) / avg
        ext = r.get("ext")
        base = r.get("base")
        extending = (ext is not None and base is not None and abs(ext) > abs(base))
        score = (1 if extending else 0, mult)
        if best is None or score > best[0]:
            best = (score, r, mult, extending)
    if not best:
        return None
    _, r, mult, extending = best
    ev = []
    ev.append(f"{r['move']:+.2f}%")
    if r.get("avg"):
        ev.append(f"{r['avg']:.2f}% mean absolute daily move over the last "
                  f"{AVG_MOVE_WINDOW} completed sessions")
    ev.append(f"{mult:.1f}x that average")
    if r.get("ref"):
        ev.append(f"reference close {r['ref']['ref_close']:.2f} dated "
                  f"{r['ref']['ref_close_asof']}")
    ev.append(f"US access: {r.get('tradeable')}")
    if extending and r.get("ext") is not None and r.get("base") is not None:
        ev.append(f"the move now ({r['ext']:+.2f}%) is larger than the move it follows "
                  f"({r['base']:+.2f}%)")
    return {"name": r["name"], "move": r["move"], "mult": mult, "extending": extending,
            "evidence": ", ".join(ev)}


REGION_LABEL = {"US": "US", "EU": "EU/UK", "AU": "AU (ASX)"}
region_rows = {k: reaction_rows(k) for k in ("US", "EU", "AU")}
hypotheses = {k: not_yet_priced(k, region_rows[k]) for k in ("US", "EU", "AU")}
adr_n = sum(1 for k in ("EU", "AU") for r in region_rows[k] if str(r.get("tradeable")).startswith("ADR"))
foreign_only_n = sum(1 for k in ("EU", "AU") for r in region_rows[k] if r.get("tradeable") == "none")
us_published = len(tagged) + len(quiet)

# ------------------------------------------------------- the settlement pass
# WHY A SECOND SLOT. The 08:00 ET scan publishes the EU/UK session MID-FLIGHT
# (it closes 11:30 ET in winter), so the EU move it prints is a snapshot taken
# minutes after the reaction started. Measured over the 2026-11-05/06/09 runs
# against each session's settled close: the median EU row finished 0.9-2.1pp
# away, the worst 12.7pp, and roughly HALF the rows were more than 1pp off.
# The 12:15 ET pass republishes the same rows with their SETTLED close and
# move, and carries the morning's move beside it, so the reader can see how
# much of the reaction survived - and so the routine MEASURES its own live
# snapshot instead of asking the reader to trust it.
def read_morning_eu():
    """The 08:00 ET scan's EU/UK move per ticker, read from the morning artifact."""
    path = os.path.join(OUT_DIR, MORNING_ARTIFACT)
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except Exception:
        return {}
    m = re.search(r"^## EU/UK[^\n]*\n(.*?)(?=^## )", text, re.M | re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", s)]
        if cells and cells[0] == "":
            cells = cells[1:]
        if len(cells) < 5 or cells[0] in ("Ticker", "—", "-"):
            continue
        if set(cells[0]) <= set("-: "):
            continue
        try:
            out[cells[0]] = float(cells[4].replace("%", "").replace("+", ""))
        except Exception:
            continue
    return out


if SETTLE_MODE:
    _now = datetime.datetime.now(ET)
    L2 = []
    B = L2.append
    _morning = read_morning_eu()
    _drifts = []
    B(f"# Earnings reaction scanner — {RUN_DATE} (EU settlement pass)")
    B("")
    B(f"- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)")
    B(fire_time_line(_now, REPLAY_DATE, "12:15:00"))
    degrade_blocked_fire(_now, REPLAY_DATE, "12:15:00", "12:15 ET settlement")
    B(f"- Run type: `settlement_pass` — the EU/UK session has closed, so the same rows as")
    B(f"  the 08:00 ET scan are republished with their SETTLED close and move.")
    B(f"- Source: TradingView public screener; Yahoo chart API as the independent")
    B(f"  reference-close source.")
    B(f"- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30")
    B(f"  ET in summer). The 08:00 ET scan's move is carried alongside each settled move")
    B(f"  so the reaction can be read as a measurement, not an impression. The US session")
    B(f"  is OPEN at 12:15 ET, so no US rows are published here - a live intraday price")
    B(f"  presented as a close would be a fabricated settle.")
    B(f"- artifact_contract: {ARTIFACT_CONTRACT}")
    B(f"- morning_artifact: earnings/{MORNING_ARTIFACT}"
      + ("" if _morning else " (NOT FOUND - the morning scan move is unavailable)"))
    B(f"- Status: `{status_word(reference_close_unverifiable(), len(DEGRADED))}`")
    B("")
    for _line in reference_close_banner():  # empty unless Yahoo blocked the run
        B(_line)
    B("## TL;DR")
    B("")
    B(f"- {len(eu_final)} EU/UK rows republished with their SETTLED close and move.")
    if _morning:
        _matched = [(g(r['d'], 'name'), _morning[g(r['d'], 'name')], g(r['d'], 'change'))
                    for r in eu_final if g(r['d'], 'name') in _morning]
        _drifts = [abs(s - c) for _, s, c in _matched]
        _over1 = sum(1 for x in _drifts if x > 1.0)
        if _drifts:
            _med = sorted(_drifts)[len(_drifts) // 2]
            B(f"- {len(_matched)} of them also appear in the 08:00 ET scan: the settled move")
            B(f"  differs from the scan move by a median of {_med:.2f}pp and a maximum of")
            B(f"  {max(_drifts):.2f}pp; {_over1} of {len(_matched)} rows moved more than 1pp")
            B(f"  between the scan and the close.")
    else:
        B(f"- The 08:00 ET scan artifact was not found, so the scan-to-close comparison is")
        B(f"  unavailable for this run.")
    _big = max(eu_final, key=lambda r: abs(g(r['d'], 'change'))) if eu_final else None
    if _big:
        B(f"- Biggest settled EU/UK move: {g(_big['d'], 'name')} "
          f"({g(_big['d'], 'change'):+.2f}%, {_big['market']}).")
    B("")
    B("## EU/UK — Settled table")
    B("")
    B("| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |")
    B("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r0 in eu_final:
        d = r0["d"]
        r = r0["ref"]
        rc, rs, ra, sa = ref_cols(r)
        cat, earn = catalyst_cell(g(d, "name"), "EU")
        nm = g(d, "name")
        scan_move = _morning.get(nm)
        settled = g(d, "change")
        delta = None if scan_move is None else settled - scan_move
        B(f"| {nm} | {r0['market']} | {g(d,'exchange')} | {g(d,'close')} | "
          f"{settled:+.2f} | "
          f"{'—' if scan_move is None else f'{scan_move:+.2f}'} | "
          f"{'—' if delta is None else f'{delta:+.2f}'} | "
          f"{g(d,'currency')} | {multiple(settled, (r or {}).get('avg_daily_move'))} | "
          f"{guidance_ratio_cell(nm, 'EU', settled)} | "
          f"{rc} | {rs} | {ra} | {sa} | {settle_state(r)} | "
          f"{us_tradeable_foreign(nm, g(d,'country'))} | "
          f"{er_cell(g(d,'name'), 'EU', g(d,'earnings_release_date'), r0.get('market'))} | {earn} | {cat} |")
    if not eu_final:
        B("— | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | —")
    B("")
    B("## Source health")
    B("")
    B(f"- scanner_calls: {health['scanner_calls']} | scanner_errors: {health['scanner_errors']}")
    B(f"- pipeline_version: {SCRIPT_VERSION}")
    B(f"- eu_venue_duplicates_dropped: {health['eu_venue_duplicates_dropped']} (rows that")
    B(f"  carried one company quoted on several venues of the same market; the market's")
    B(f"  PRIMARY venue is kept - its print is the official close and the only one whose")
    B(f"  implied reference base matches the venue's own prior close)")
    B(f"- eu_backfilled_rows: {health['eu_backfilled_rows']} (rows published because a")
    B(f"  market's slot was freed by a row that died at the reference-close gate - a dead")
    B(f"  row must not take its market's slot with it)")
    B(f"- reference_close_fallback_symbols: {health['cross_check_fallback_symbols']} (rows whose")
    B(f"  Yahoo symbol does not exist, resolved through another spelling of the SAME company")
    B(f"  - checked against Yahoo's own name for it, never a guess)")
    B(f"- settlement: the EU/UK session is CLOSED at this fire, so every row's `Settle`")
    B(f"  cell reads `settled` and its move is the session's own move.")
    B(f"- morning_artifact: {INPUT_PROV['morning']}")
    B(f"- catalyst_catalog: {INPUT_PROV['catalog']}")
    B(f"- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN")
    B(f"  region; the same ticker on another venue is a different company and is not used.")
    B(f"- scan_to_settle: {len(_drifts)} rows compared with the 08:00 ET scan"
      + (f", median drift {sorted(_drifts)[len(_drifts)//2]:.2f}pp, max {max(_drifts):.2f}pp, "
         f"{sum(1 for x in _drifts if x > 1.0)} rows more than 1pp apart"
         if _drifts else ""))
    cc = health["cross_check"]
    B(f"- reference_close (screener vs Yahoo, resolved BEFORE the table was built): "
      f"agree={cc['agree']} mismatch={cc['mismatch']} unverified={cc['unverified']} "
      f"stale_reference={cc['stale']}")
    B(f"- rows_dropped_stale_ref: {health['rows_dropped_stale_ref']} | "
      f"rows_dropped_unresolved_ref: {health['rows_dropped_unresolved_ref']}")
    # ---- the date-provenance disclosures the contract requires ----------
    #
    # WHY THIS BLOCK EXISTS (2026-11-16). The checker gates the earnings-date
    # quality table, the `earnings_dates:` census, `earnings_field_stale_rows`,
    # the catalyst budget split and `earnings_tiers` on the PIPELINE VERSION,
    # not on the artifact kind. The 08:00 ET scan branch has rendered all five
    # since pipeline 2026-11-15.5; the 12:15 ET settlement branch rendered
    # NONE of them, so every settlement artifact produced by that pipeline
    # failed five contract gates (measured on the 2026-11-16 fire). The fix
    # belongs HERE, rendering the lines from THIS pass's own data - relaxing
    # the checker would have left the reader with an unprovable date and a
    # gate that no longer says anything.
    _eu_prev = prior_session_date(RUN_DATE, "EU")
    _fresh_n = _near_n = 0
    for _r0 in eu_final:
        _d0 = _r0["d"]
        _ed, _esrc = earnings_date_for(g(_d0, "name"), "EU",
                                        g(_d0, "earnings_release_date"),
                                        _r0.get("market"))
        if not _ed:
            continue
        if _ed == RUN_DATE:
            _fresh_n += 1
        elif _ed == _eu_prev:
            _near_n += 1
    B(f"- earnings_field_stale_rows: {health['earnings_field_stale_rows']} "
      f"(the bulk earnings calendar reaches the US only, and this artifact "
      f"publishes no US row, so the screener's own field is the only source "
      f"for its dates - a stale date here is POSSIBLE and is not detected)")
    B(f"- earnings_dates: the published `Last earnings` date by source - "
      f"catalog (researched) {health['earnings_date_sources']['catalog']}, "
      f"calendar {health['earnings_date_sources']['calendar']}, "
      f"asx {health['earnings_date_sources']['asx']}, "
      f"screener {health['earnings_date_sources']['screener']}. The chain is "
      f"researched -> calendar (US) -> ASX feed (AU) -> the screener's field, "
      f"which is the FALLBACK and the one that lags. This pass publishes the "
      f"EU/UK rows only, so its dates come from the researched catalog and the "
      f"screener's field; no bulk calendar or ASX feed reaches a European "
      f"venue - each bulk feed is consulted only for its own market.")
    B(f"- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the "
      f"settlement pass performs NO new catalyst lookups (no research happens "
      f"in this slot); every catalyst cell is merged from the 08:00 ET run's "
      f"catalog, and a row may only use a catalog entry from its OWN region.")
    B(f"- earnings_tiers: fresh={_fresh_n} near={_near_n} (fresh = the row's "
      f"earnings event is dated on the session that just settled, near = the "
      f"previous session; measured over THIS table's rows - the 08:00 scan "
      f"ranks the US rows by the same key)")
    _q = earnings_date_quality()
    _qseen = {_m for _m, *_ in _q}
    for _m in ("us", "au"):
        # The two tables the 08:00 scan publishes and THIS pass does not: the
        # US session is open at 12:15 ET, and the AU rows belong to the scan.
        # A zero row is the truth here - 0 rows published, not a failed scan.
        if _m not in _qseen:
            _q.append((_m, 0, 0, None, 0, 0))
    _q.sort()
    _q_with_rows = [x for x in _q if x[1]]
    _fresh_mkts = sum(1 for _m, _r, _n, _med, _l7, _l30 in _q_with_rows
                      if _med is not None and _med <= 14)
    B(f"- earnings_date_quality: {_fresh_mkts} of {len(_q_with_rows)} markets "
      f"that publish rows here publish a FRESH earnings date (median age "
      f"<= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is "
      f"open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a "
      f"failed scan. The table below gives each market's rows, the rows with "
      f"NO date at all, the median age of the published date and the rows "
      f"within 7 and 30 days - the reader sees the input quality instead of "
      f"trusting it")
    B("| market | rows | no date | median age | <=7d | <=30d |")
    B("|---|---|---|---|---|---|")
    for _m, _r, _n, _med, _l7, _l30 in _q:
        B(f"| {_m} | {_r} | {_n} | {str(_med) + 'd' if _med is not None else 'n/a'} | "
          f"{_l7} | {_l30} |")
    # The settle pass had no Yahoo line at all, so a rate limit here was
    # invisible except as a short table. It now carries the same line as the
    # 08:00 scan, breaker state included.
    B(yahoo_breaker_line())
    record_yahoo_rate_limit()   # before the count, so the count includes it
    B(f"- degraded_sources: {len(DEGRADED)}")
    if DEGRADED:
        B(f"  (the chat reply's `errors:` MUST equal this number - one entry per degraded")
        B(f"  source, not one per run)")
        for i, (s, d) in enumerate(DEGRADED, 1):
            B(f"  {i}. {s} — {d}")
    else:
        B("  (none - every source answered for every published row)")
    for _l in excluded_symbols_line():
        B(_l)
    B("")
    B("## Audit line")
    B("")
    B(f"`earnings-reaction mode=settle target=earnings-reactions:{RUN_DATE} "
      f"eu_rows={len(eu_final)} scan_matched={len(_drifts)} "
      f"scan_to_settle_median_pp={sorted(_drifts)[len(_drifts)//2] if _drifts else 'n/a'} "
      f"catalyst_lookups={sum(len(v) for v in catalysts.values())} "
      f"rows_dropped_stale_ref={health['rows_dropped_stale_ref']} "
      f"degraded_sources={len(DEGRADED)}`")
    B("")
    _out = os.path.join(OUT_DIR, OUT_NAME)
    refuse_shifted_tables("\n".join(L2))
    with open(_out, "w") as fh:
        fh.write("\n".join(L2))
    print(f"WROTE {_out} ({os.path.getsize(_out)} bytes)")
    print(f"REPLY_ERRORS: {len(DEGRADED)}")
    print(json.dumps({"mode": "settle", "eu_rows": len(eu_final),
                      "scan_matched": len(_drifts),
                      "scan_to_settle_max_pp": round(max(_drifts), 3) if _drifts else None,
                      "degraded_sources": len(DEGRADED)}))
    sys.exit(0)


L = []
A = L.append
A(f"# Earnings reaction scanner — {RUN_DATE}")
A("")
_now = datetime.datetime.now(ET)
_weekend = _now.isoweekday() > 5
_offcycle = (_now.hour != 8) or _weekend
A(f"- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)")
A(fire_time_line(_now, REPLAY_DATE, "08:03:00"))
degrade_blocked_fire(_now, REPLAY_DATE, "08:00:00", "08:00 ET scan")
if _offcycle:
    A(f"- Run type: `validation_run_offcycle` — the fire was NOT at the canonical 08:00 ET")
    A(f"  weekday slot.")
    if _weekend:
        A(f"  It is a weekend, so US/EU/ASX cash markets are closed and the extended-hours")
        A(f"  columns carry the PRIOR session's prints. Treat every pre-market/post-market")
        A(f"  number as a historical value, not a live gap.")
    else:
        A(f"  It fired at {_now.strftime('%H:%M')} ET on a weekday. The pre-market columns are")
        A(f"  live only if the fire was before the 09:30 ET US open; after that they are")
        A(f"  frozen at the open. The 08:00 ET fire is the one the skill is designed for.")
    A(f"  The scheduled weekday fire at 08:00 ET produces the live version.")
else:
    A(f"- Run type: `scheduled_scan`")
A(f"- Source: TradingView public screener (`scanner.tradingview.com/<market>/scan`);")
A(f"  Yahoo chart API as the independent reference-close source.")
A(f"- Method: 6 passes (US top-200 mcap, US prior-session movers, US pre-market gaps,")
A(f"  EU/UK movers, ASX movers, APAC/Gulf movers). Volume floor {MIN_VOLUME:,} on every session-volume")
A(f"  pass; Pass B2 floors PRE-market volume at {PREMARKET_GAP_MIN_VOLUME:,} shares; `country` filter for")
A(f"  primary listings; exchange drop-list applied.")
A(f"- artifact_contract: {ARTIFACT_CONTRACT}")
A(f"- settlement_state: every foreign row carries a `Settle` cell - `live` when the row's")
A(f"  session bar is an in-progress bar, `settled` when it is a completed session. The")
A(f"  EU/UK session is still OPEN at the 08:00 ET fire (it closes 11:30 ET in winter), so")
A(f"  its rows read `live`: the move is a mid-session snapshot, not the session's result.")
A(f"- ref_close_source: yahoo_chart_daily (Yahoo Finance daily chart bars; the base")
A(f"  every published row is measured against)")
# `ok` unless a source degraded the run (`degraded`) or Yahoo's rate limit decided
# what was published (the breaker latched, or every Yahoo answer was a 429).
A(f"- Status: `{status_word(reference_close_unverifiable(), len(DEGRADED))}`")
A("")
for _line in reference_close_banner():      # empty unless Yahoo blocked the run
    A(_line)
A("## TL;DR")
A("")
amc = [c for _, c in tagged if c["tag"] == "AMC_REACTION"]
gaps = [c for _, c in tagged if c["tag"] == "PRE_GAP"]

big_us = max(tagged, key=lambda t: t[1]["mx"]) if tagged else None
big_eu = max(eu_final, key=lambda r: abs(g(r["d"], "change"))) if eu_final else None
big_au = max(au, key=lambda r: abs(g(r["d"], "change"))) if au else None
big_apac = max(apac, key=lambda r: abs(g(r["d"], "change"))) if apac else None
_eu_live = sum(1 for r in eu_final if settle_state(r.get("ref")) == "live")
A(f"- {len(amc)} AMC reactions, {len(gaps)} pre-market gaps, {len(bod)} without extended-hours data; "
  f"{len(eu_final)} EU/UK and {len(au)} ASX movers, {len(apac)} APAC/Gulf movers.")
A(f"- Pass B2 (the US pre-market gap scan) met the filter on {B2_STATS['candidates']} names "
  f"({B2_STATS['up']} up, {B2_STATS['down']} down); {B2_STATS['deduped']} were already a Pass A/B "
  f"row and are recorded as dedupes, and {B2_STATS['published']} reached a table.")
if big_us:
    A(f"- Biggest US extended-hours move: {big_us[1]['name']} "
      f"{big_us[1]['tag']} ({pct(big_us[1]['mx'])}%).")
if big_eu:
    A(f"- Biggest EU/UK move: {g(big_eu['d'], 'name')} ({g(big_eu['d'], 'change'):+.2f}%, "
      f"{big_eu['market']}).")
if big_au:
    A(f"- Biggest ASX move: {g(big_au['d'], 'name')} ({g(big_au['d'], 'change'):+.2f}%).")
if big_apac:
    A(f"- Biggest APAC/Gulf move: {g(big_apac['d'], 'name')} "
      f"({g(big_apac['d'], 'change'):+.2f}%, {big_apac['market']}).")
A(f"- {len(eu_final) - _eu_live} of the {len(eu_final)} EU/UK rows are SETTLED and "
  f"{_eu_live} are LIVE (mid-session). The 12:15 ET settlement pass publishes where those")
A(f"  live moves actually closed.")
A(f"- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row")
A(f"  whose lookup was not performed carries NO verdict — only a researched row does.")
A("")
A("## Actionable read")
A("")
A(f"- **Move vs this name's own history.** The `Move vs avg daily` column divides the")
A(f"  reaction by the name's own mean absolute daily move over its last")
A(f"  {AVG_MOVE_WINDOW} completed sessions. A -27% move in a name that averages +-3% is a")
A(f"  different event from a -8% move in a name that averages +-7%.")
A(f"- **US-actionable rows (US-returnable) vs foreign-only.** {us_published} published US rows are on a")
A(f"  US venue and are the US-actionable rows of this artifact; {adr_n} more foreign reactions have a US ADR line")
A(f"  (the `US tradeable` column carries the ticker); {foreign_only_n} are foreign-only and")
A(f"  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at")
A(f"  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.")
for key in ("US", "EU", "AU"):
    h = hypotheses[key]
    if not h:
        A(f"- **Not yet fully priced — {REGION_LABEL[key]}:** no published row carries the")
        A(f"  average daily move needed to judge this, so no candidate is named.")
        continue
    tail = ("the reaction is still being repriced"
            if h["extending"] else
            "the move is not currently extending beyond the move it follows")
    A(f"- **Not yet fully priced — {REGION_LABEL[key]} (hypothesis, not a recommendation).**")
    A(f"  {h['name']} — {h['evidence']}; {tail}. Hypothesis only: this artifact states no")
    A(f"  direction and no trade.")
A("")
A("## US — Headline table")
A("")
A("| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for sym, c in tagged:
    r = us_ref.get(sym)
    rc, rs, ra, sa = ref_cols(r)
    cat, earn = catalyst_cell(c["name"], "US")
    A(f"| {c['name']} | {c['ex']} | {c['close']} | {c['change']:.2f} | "
      f"{pct(c['pm'])} | {pct(c['po'])} | {multiple(headline_move(c), (r or {}).get('avg_daily_move'))} | "
      f"{guidance_ratio_cell(c['name'], 'US', headline_move(c))} | "
      f"{rc} | {rs} | {ra} | {c.get('us_tradeable','—')} | {er_cell(c['name'], 'US', c.get('er'), 'US')} | {c['tag']} | {earn} | {cat} |")
A("")
A("## US — QUIET one-liners")
A("")
A("| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for sym, c in quiet[:15]:
    r = us_ref.get(sym)
    rc, rs, ra, sa = ref_cols(r)
    cat, earn = catalyst_cell(c["name"], "US")
    A(f"| {c['name']} | {c['ex']} | {c['change']:.2f} | {pct(c['pm'])} | {pct(c['po'])} | "
      f"{multiple(headline_move(c), (r or {}).get('avg_daily_move'))} | "
      f"{guidance_ratio_cell(c['name'], 'US', headline_move(c))} | "
      f"{rc} | {rs} | {ra} | {c.get('us_tradeable','—')} | {earn} | {cat} |")
if not quiet:
    A("— | — | — | — | — | — | — | — | — | — | — | — | —")
A("")
A("## EU/UK — Headline table")
A("")
A("| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r0 in eu_final:
    d = r0["d"]
    r = r0["ref"]
    rc, rs, ra, sa = ref_cols(r)
    cat, earn = catalyst_cell(g(d, "name"), "EU")
    A(f"| {g(d,'name')} | {r0['market']} | {g(d,'exchange')} | {g(d,'close')} | "
      f"{g(d,'change'):+.2f} | {g(d,'currency')} | {multiple(g(d,'change'), (r or {}).get('avg_daily_move'))} | "
      f"{guidance_ratio_cell(g(d,'name'), 'EU', g(d,'change'))} | "
      f"{rc} | {rs} | {ra} | {sa} | {settle_state(r)} | {us_tradeable_foreign(g(d,'name'), g(d,'country'))} | "
      f"{er_cell(g(d,'name'), 'EU', g(d,'earnings_release_date'), r0.get('market'))} | {earn} | {cat} |")
A("")
A("## AU (ASX) — Headline table")
A("")
A("| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r0 in au:
    d = r0["d"]
    r = r0["ref"]
    rc, rs, ra, sa = ref_cols(r)
    cat, earn = catalyst_cell(g(d, "name"), "AU")
    A(f"| {g(d,'name')} | {g(d,'exchange')} | {g(d,'close')} | {g(d,'change'):+.2f} | "
      f"{g(d,'currency')} | {multiple(g(d,'change'), (r or {}).get('avg_daily_move'))} | "
      f"{guidance_ratio_cell(g(d,'name'), 'AU', g(d,'change'))} | "
      f"{rc} | {rs} | {ra} | {sa} | {settle_state(r)} | {us_tradeable_foreign(g(d,'name'), g(d,'country'))} | "
      f"{er_cell(g(d,'name'), 'AU', g(d,'earnings_release_date'), 'AU')} | {earn} | {cat} |")
A("")
A("## APAC/Gulf — Headline table")
A("")
A("| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r0 in apac:
    d = r0["d"]
    r = r0["ref"]
    rc, rs, ra, sa = ref_cols(r)
    cat, earn = catalyst_cell(g(d, "name"), "APAC/Gulf")
    A(f"| {g(d,'name')} | {r0['market']} | {g(d,'exchange')} | {g(d,'close')} | "
      f"{g(d,'change'):+.2f} | {g(d,'currency')} | {multiple(g(d,'change'), (r or {}).get('avg_daily_move'))} | "
      f"{guidance_ratio_cell(g(d,'name'), 'APAC/Gulf', g(d,'change'))} | "
      f"{rc} | {rs} | {ra} | {sa} | {settle_state(r)} | {us_tradeable_foreign(g(d,'name'), g(d,'country'))} | "
      f"{er_cell(g(d,'name'), 'APAC/Gulf', g(d,'earnings_release_date'), r0.get('market'))} | {earn} | {cat} |")
if not apac:
    A("— | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | —")
A("")
A("## Source health")
A("")
A(f"- scanner_calls: {health['scanner_calls']} | scanner_errors: {health['scanner_errors']}")
A(f"- markets_scanned: US + {len(EU_MARKETS)} EU/UK + ASX + {len(APAC_MARKETS)} APAC/Gulf "
  f"({', '.join(APAC_MARKETS)})")
A(f"- pipeline_version: {SCRIPT_VERSION}" +
  (f" | self-healed at start of run from {SELF_HEALED['from']} to {SELF_HEALED['to']} "
   f"via {SELF_HEALED['source']} (the cron's fetch served a stale copy)"
   if SELF_HEALED["done"] else ""))
A(f"- eu_venue_duplicates_dropped: {health['eu_venue_duplicates_dropped']} (rows that "
  f"carried one company quoted on several venues of the same market; the market's "
  f"PRIMARY venue is kept - its print is the official close and the only one whose "
  f"implied reference base matches the venue's own prior close)")
A(f"- eu_backfilled_rows: {health['eu_backfilled_rows']} (rows published because a "
  f"market's slot was freed by a row that died at the reference-close gate - a dead "
  f"row must not take its market's slot with it)")
A(f"- reference_close_fallback_symbols: {health['cross_check_fallback_symbols']} (rows "
  f"whose Yahoo symbol does not exist, resolved through another spelling of the SAME "
  f"company - checked against Yahoo's own name for it, never a guess)")
A("- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every "
  "winter fire)")
A("- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in "
  "winter, 08:00-13:30 UTC in summer)")
A("- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a "
  "daily bar at the session open, so the ET stamp of the SAME session shifts by one "
  "hour across a DST boundary; a modal filter kept the OLDER bars and discarded the "
  "NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX "
  "rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).")
A(yahoo_breaker_line())
cc = health["cross_check"]
A(f"- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): "
  f"agree={cc['agree']} mismatch={cc['mismatch']} unverified={cc['unverified']} "
  f"stale_reference={cc['stale']}")
A(f"  method: the screener's implied reference close (close / (1 + change/100)) is compared")
A(f"  with Yahoo's own reference close. A match proves the move was measured against the")
A(f"  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).")
A(f"  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.")
A(f"  Yahoo bar mode: {json.dumps(cc['by_mode'])} (closed = last completed session bar;")
A(f"  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)")
if cc["drift"]:
    _dr = sorted(abs(x) for x in cc["drift"])
    A(f"  live drift between the screener snapshot and the later Yahoo print: "
      f"median={_dr[len(_dr)//2]:.2f}pp max={_dr[-1]:.2f}pp (expected on a live market)")
if cc["mismatch_detail"]:
    A(f"- cross_check mismatches: {json.dumps(cc['mismatch_detail'])}")
A(f"- rows_dropped_stale_ref: {health['rows_dropped_stale_ref']} "
  f"(rows whose screener-implied reference close disagreed with Yahoo's by more than "
  f"{REF_CLOSE_TOLERANCE_PCT}%; they are dropped, not published)")
A(f"- rows_dropped_unresolved_ref: {health['rows_dropped_unresolved_ref']} "
  f"(rows whose reference close could not be resolved from Yahoo at all - the base of the "
  f"move is unverifiable, so the row is dropped rather than published with a '—' base)")
if cross_region_dropped:
    A(f"- cross_region_rows_dropped: {cross_region_dropped} (the same name on a US venue "
      f"and a foreign venue - the US row is kept so the name appears exactly once)")
pmc = health["premarket_check"]
A(f"- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, "
  f"base = the IMMEDIATELY prior session's close): "
  f"checked={pmc['checked']} within_1pp={pmc['within_1pp']} within_3pp={pmc['within_3pp']} "
  f"unavailable={pmc['unavailable']}")
if pmc["outliers"]:
    A(f"  us_premarket outliers (>3pp; thin pre-market books, not a screener error): "
      f"{json.dumps(pmc['outliers'])}")
A(f"- markets_with_lt5_rows: {health['empty_markets'] or 'none'}")
A(f"  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on")
A(f"  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session")
A(f"  (a broad up-day); a small 'egreater' count usually means a small market with few")
A(f"  names above the $1B market-cap floor. Check the median change before calling it a gap.")
A(f"- filters: volume>{MIN_VOLUME} (removes stale-reference rows), country=home for EU/UK/AU,")
A(f"  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded")
A(f"- pass_b2 (US pre-market gap scan - \"gapped today, flat yesterday\"): "
  f"candidates={B2_STATS['candidates']} deduped_against_pass_a_b={B2_STATS['deduped']} "
  f"published={B2_STATS['published']} (up={B2_STATS['up']} down={B2_STATS['down']})")
A(f"  filter: US venues, market_cap_basic > ${PREMARKET_GAP_MIN_MCAP:,}, close > ${PREMARKET_GAP_MIN_CLOSE}, "
  f"|premarket_change| >= {PREMARKET_GAP_MIN_PCT}%, premarket_volume >= {PREMARKET_GAP_MIN_VOLUME:,} shares; "
  f"two scans (up and down) because a scanner filter is AND-ed")
A(f"  why it exists: on 2026-11-13 a name that was FLAT in the prior session and is not a $20bn "
  f"mega-cap fell through Pass A and Pass B, so LFTO (+30.63% on the day) and SBC (+37.64%) were "
  f"both missed by the routine that exists to catch same-session earnings reactions")
A(f"  column measurement (2026-11-15, market `america`, US stocks): `premarket_change` and "
  f"`premarket_volume` are available as BOTH a column and a FILTER (an unknown field returns 200 "
  f"with zero rows, so the counts are the proof); `gap` also exists but it is the REGULAR SESSION "
  f"OPEN gap, which is not knowable at the 08:00 ET fire, so `premarket_change` is the column used")
A(f"  the pre-market volume floor is a DIFFERENT measure from the session-volume floor: at the "
  f"08:00 ET fire the regular session has not opened, so `volume` is 0 for every candidate and no "
  f"session-volume filter is applied to this pass")
A(f"- volume_floor_note: volume>{MIN_VOLUME} removes MOST stale-reference rows, but a row can")
A(f"  still sit on a stale reference when its only volume came from one thin day (verified")
A(f"  2026-10-26: LSE 50GP cleared the floor on 12,000 shares dated 2026-10-15 while Yahoo")
A(f"  showed no bar for the scan date). The reference-close cross-check is what catches")
A(f"  those; rows that fail it are dropped from the tables, not published.")
A(f"- us_preferred_dropped: {a_dropped_pref}")
A(f"- bod_no_extended_hours: {len(bod)} (deferred to the next scan; not in the headline table)")
A(f"- earnings_source: screener `earnings_release_date` (last FULL report) + "
  f"`earnings_release_next_date` (next scheduled)")
A(f"- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or")
A(f"  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while")
A(f"  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the")
A(f"  headline itself; the calendar field is a screen, not a verdict.")
A(f"- us_line_index: {'ok' if health['us_line_index_ok'] else 'EMPTY'} "
  f"(US-listed lines for the {len(FOREIGN_HOME_COUNTRIES)} foreign home countries, both "
  f"scanner types; the `US tradeable` column is ADR / US-listed / none)")
A(f"- catalyst_note: {catalyst_note if catalyst_note else 'none'}")
A(f"- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;")
A(f"  the same ticker on another venue is a different company and is not used.")
A(f"- catalyst_budget: {CAT_ALLOC['US']} US + {CAT_ALLOC['EU']} EU + "
  f"{CAT_ALLOC['AU']} AU + {CAT_ALLOC['APAC']} APAC/Gulf = "
  f"{sum(CAT_ALLOC.values())} lookups per run (cap {CATALYST_TOTAL_CAP}), "
  f"allocated by the evidence gap: the US slice covers the rows whose earnings "
  f"event can still explain today's move, the EU/AU/APAC floors are never "
  f"squeezed because no bulk calendar reaches those markets, and whatever the "
  f"US slice does not need goes to the region with the most unexplained rows; "
  f"{len(OUTLIER_US)} of the US lookups are the outlier reserve (the largest US movers "
  f"that no dated earnings event explains, |move| >= {OUTLIER_MIN_MOVE:.0f}%"
  f"{': ' + ', '.join(c['name'] for c in OUTLIER_US) if OUTLIER_US else ''})")
A(f"- earnings_calendar: Nasdaq public earnings calendar "
  f"(calls={health['calendar_calls']} errors={health['calendar_errors']} "
  f"symbols={health['calendar_symbols']}"
  + (f", {health['calendar_dates_skipped']} date(s) not called after the origin "
     f"was proven unreachable" if health["calendar_dates_skipped"] else "")
  + f") - the source of record for the US "
  f"earnings date, and the ranking key for the search budget")
if health["calendar_symbols"]:
    A(f"- earnings_field_stale_rows: {health['earnings_field_stale_rows']} "
      f"(the screener's earnings_release_date disagreed with the calendar; the "
      f"calendar's date is published)")
    if STALE_FIELD_ROWS:
        A(f"- earnings_field_stale_detail: {json.dumps(STALE_FIELD_ROWS[:20])}")
else:
    A(f"- earnings_field_stale_rows: {health['earnings_field_stale_rows']} "
      f"(the bulk earnings calendar did not answer, so the screener's field "
      f"COULD NOT be cross-checked against it - a stale date in the US table is "
      f"POSSIBLE and is not detected)")
A(f"- earnings_dates: the published `Last earnings` date by source - "
  f"catalog (researched) {health['earnings_date_sources']['catalog']}, "
  f"calendar {health['earnings_date_sources']['calendar']}, "
  f"asx {health['earnings_date_sources']['asx']}, "
  f"screener {health['earnings_date_sources']['screener']}. The chain is "
  f"researched -> calendar (US) -> ASX feed (AU) -> the screener's field, "
  f"which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the "
  f"previous quarter's date on the morning it reported, and MEKO, NORBT and FG "
  f"carried July and August dates on the morning they all reported).")
A(f"- earnings_calendar_fallback: "
  f"{'screener_next_date' if health['calendar_fallback_rows'] else 'none'} "
  f"({health['calendar_fallback_rows']} US row(s) got their earnings event from the "
  f"screener's own fields because the bulk calendar had no record for them, of which "
  f"{health['calendar_fallback_fresh']} are FRESH - the calendar is the source of "
  f"record when it answers and this screen stands in when it does not; the tier "
  f"only decides who gets looked up, the research publishes the verdict)")
if SUSPECT_STALE_ROWS:
    A(f"- suspect_stale_field_rows: {health['suspect_stale_field_rows']} (rows whose "
      f"screener last-report field is OLDER than the scan date while their "
      f"next-report field says the report is due today - the field lags, so the "
      f"published date for these rows may be a quarter old; the published date is "
      f"the field's value, never an inferred one, and a researched row's date is "
      f"the researched one: {json.dumps(SUSPECT_STALE_ROWS[:20])})")
A(f"- asx_announcements: {health['asx_ann_rows']} results-classified "
  f"announcement(s) for the last ASX session (calls={health['asx_ann_calls']} "
  f"errors={health['asx_ann_errors']}); the announcement date IS the report date, "
  f"and the meeting/AGM/offer/assay headlines are excluded because they are not "
  f"reports")
_q = earnings_date_quality()
_qseen = {_m for _m, *_ in _q}
for _m in ("us", "au"):
    # The checker's quality gate requires BOTH of these markets to be in the
    # table whether or not they published a row. The settle pass already adds
    # the zero rows; the scan pass did not, so a scan run whose ASX table came
    # out EMPTY failed the checker and published nothing (measured 2026-12-01).
    # A zero row is the truth: 0 rows published, not a failed scan.
    if _m not in _qseen:
        _q.append((_m, 0, 0, None, 0, 0))
_q.sort()
_q_with_rows = [x for x in _q if x[1]]
_fresh_mkts = sum(1 for _m, _r, _n, _med, _l7, _l30 in _q_with_rows
                  if _med is not None and _med <= 14)
A(f"- earnings_date_quality: {_fresh_mkts} of {len(_q_with_rows)} markets that publish "
  f"rows publish a FRESH earnings date (median age <= 14d); the table below gives each "
  f"market's rows, the rows with NO date at all, the median age of the published date "
  f"and the rows within 7 and 30 days - the reader sees the input quality instead of "
  f"trusting it")
A("| market | rows | no date | median age | <=7d | <=30d |")
A("|---|---|---|---|---|---|")
for _m, _r, _n, _med, _l7, _l30 in _q:
    A(f"| {_m} | {_r} | {_n} | {str(_med) + 'd' if _med is not None else 'n/a'} | "
      f"{_l7} | {_l30} |")
A(f"- earnings_tiers: fresh={len(FRESH_US)} near={len(NEAR_US)} "
  f"(fresh = the report is dated on the scan date, near = the previous session)")
A(f"- one_table_rule: each name appears exactly once, in exactly one table, with its")
A(f"  catalyst in that row's last column. There is no separate catalysts section.")
A(f"- data_date: US regular session close of the prior trading day; extended-hours columns")
A(f"  carry the prior session's prints")
A(f"- settlement_state: {_settle_summary()}")
A(f"- rows_per_market (EU/UK, cap {EU_MARKET_CAP}/market): "
  f"{health.get('rows_per_market') or {}} — the cap stops one thin market taking the table; "
  f"the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and "
  f"Greece never appeared once.")
A(f"- rows_per_market (APAC/Gulf, cap {APAC_MARKET_CAP}/market): "
  f"{health.get('rows_per_market_apac') or {}}")
A(f"- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,")
A(f"  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog")
A(f"  holds only media + credential tools). The public screener replaces them.")
A("")
record_yahoo_rate_limit()     # before the count, so the count includes it
A(f"- degraded_sources: {len(DEGRADED)}")
if DEGRADED:
    A(f"  (the chat reply's `errors:` MUST equal this number - one entry per degraded")
    A(f"  source, not one per run)")
    for i, (s, d) in enumerate(DEGRADED, 1):
        A(f"  {i}. {s} — {d}")
else:
    A("  (none - every source answered for every published row)")
for _l in excluded_symbols_line():
    A(_l)
A("")
A("## Audit line")
A("")
A(f"`earnings-reaction target=earnings-reactions:{RUN_DATE} candidates={len(us)} "
  f"amc_reactions={len(amc)} pre_gaps={len(gaps)} eu_reactions={len([r for r in eu_final if abs(g(r['d'],'change'))>3])} "
  f"asx_reactions={len([r for r in au if abs(g(r['d'],'change'))>3])} "
  f"apac_reactions={len([r for r in apac if abs(g(r['d'],'change'))>3])} "
  f"catalyst_lookups={sum(len(v) for v in catalysts.values())} bod={len(bod)} "
  f"pass_b2_candidates={B2_STATS['candidates']} pass_b2_dedup={B2_STATS['deduped']} "
  f"pass_b2_published={B2_STATS['published']} "
  f"earnings_calendar_rows={health['calendar_symbols']} "
  f"earnings_tiers_fresh={len(FRESH_US)} earnings_tiers_near={len(NEAR_US)} "
  f"earnings_field_stale_rows={health['earnings_field_stale_rows']} "
  f"calendar_fallback_rows={health['calendar_fallback_rows']} "
  f"calendar_fallback_fresh={health['calendar_fallback_fresh']} "
  f"suspect_stale_field_rows={health['suspect_stale_field_rows']} "
  f"earnings_dates_catalog={health['earnings_date_sources']['catalog']} "
  f"earnings_dates_asx={health['earnings_date_sources']['asx']} "
  f"asx_ann_rows={health['asx_ann_rows']} "
  f"rows_dropped_stale_ref={health['rows_dropped_stale_ref']} "
  f"rows_dropped_unresolved_ref={health['rows_dropped_unresolved_ref']} "
  f"degraded_sources={len(DEGRADED)}`")
A("")

out = os.path.join(OUT_DIR, OUT_NAME)
refuse_shifted_tables("\n".join(L))
with open(out, "w") as fh:
    fh.write("\n".join(L))

targets = {"us": [{"name": c["name"], "tag": c["tag"],
                    # `company` is the SEARCH KEY for the catalyst harvest: a bare ticker
                    # returns the wrong company (measured 2026-12-09 - "CHG" returned
                    # bookstore news, "BO" returned Borr Drilling). The screener already
                    # carries the company name, so it is published instead of guessed.
                    "company": c.get("desc"),
                    "market": "us",
                    "last_earnings": cal_last_date(c["name"]) or epoch_date(c.get("er")),
                    "event_freshness": event_freshness(c),
                    "premarket_pct": c.get("pm")}
                   for c in targets_us],
           "eu": [{"name": n,
                   "company": next((g(r0['d'], 'description') for r0 in eu_final
                                    if g(r0['d'], 'name') == n), None),
                   "market": next((r0.get('market') for r0 in eu_final
                                   if g(r0['d'], 'name') == n), None),
                   "chg": next((round(g(r0['d'], 'change'), 2) for r0 in eu_final
                                if g(r0['d'], 'name') == n), None)}
                  for n in targets_eu],
           "au": [{"name": n,
                   "company": next((g(r0['d'], 'description') for r0 in au
                                    if g(r0['d'], 'name') == n), None),
                   "market": "australia",
                   "chg": next((round(g(r0['d'], 'change'), 2) for r0 in au
                                if g(r0['d'], 'name') == n), None)}
                  for n in targets_au],
           "apac": [{"name": n, "market": next((r0['market'] for r0 in apac
                                                if g(r0['d'], 'name') == n), None),
                     "company": next((g(r0['d'], 'description') for r0 in apac
                                      if g(r0['d'], 'name') == n), None),
                     "chg": next((round(g(r0['d'], 'change'), 2) for r0 in apac
                                  if g(r0['d'], 'name') == n), None)}
                    for n in targets_apac],
           "budget": CAT_ALLOC,
           "budget_total": sum(CAT_ALLOC.values()),
           "budget_cap": CATALYST_TOTAL_CAP,
           "budget_rule": ("the US slice covers the rows whose earnings event can "
                           "still explain today's move (fresh = the report is dated "
                           "on the scan date), the EU/AU/APAC floors are never "
                           "squeezed, and the leftover goes to the region with the "
                           "most unexplained rows"),
           "calendar_fallback": ("screener_next_date" if health["calendar_fallback_rows"]
                                 else "none"),
           "calendar_fallback_rows": health["calendar_fallback_rows"],
           "earnings_calendar_rows": health["calendar_symbols"],
           "asx_announcement_rows": health["asx_ann_rows"],
           "asx_fresh": sorted(c.upper() for c in ASX_ANN),
           "earnings_field_stale_rows": health["earnings_field_stale_rows"],
           "catalyst_file": CAT_FILE}
with open(os.path.join(OUT_DIR, f"{RUN_DATE}-catalyst-targets.json"), "w") as fh:
    json.dump(targets, fh, indent=2)

print(f"WROTE {out} ({os.path.getsize(out)} bytes)")
print(f"WROTE {os.path.join(OUT_DIR, f'{RUN_DATE}-catalyst-targets.json')}")
print(f"REPLY_ERRORS: {len(DEGRADED)}")
print(json.dumps({"us_total": len(us), "tagged": len(tagged), "quiet": len(quiet),
                  "eu": len(eu_final), "au": len(au),
                  "rows_dropped_stale_ref": health["rows_dropped_stale_ref"],
                  "degraded_sources": len(DEGRADED),
                  "cross_check": cc}, indent=2))
